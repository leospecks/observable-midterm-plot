"""
Download real U.S. House midterm results and turn them into midterms.csv for the map.

Source (for now): MIT Election Data + Science Lab (MEDSL) precinct-level returns
  - 2018: github.com/MEDSL/2018-elections-official   (individual_states/2018-xx-precinct-general.zip)
  - 2022: github.com/MEDSL/2022-elections-official   (individual_states/2022-xx-local-precinct-general.zip)
Each state file holds every race on the ballot, one row per precinct, candidate and voting method.

What the script does
  1. Downloads each state's zip once (cached in data_cache/).
  2. Keeps only regular (non-special) general-election U.S. House rows.
  3. Drops rows that are not votes for a candidate (undervotes, blank ballots, "PUBLIC COUNTER", ...).
  4. Avoids double counting: where a state reports each voting method *and* a TOTAL for the same
     precinct and candidate, only the TOTAL is used.
  5. Gives each candidate one party: Democrat if they ran on a Democratic line anywhere in the
     district, else Republican if on a Republican line, else other. This handles New York and
     Connecticut, where one candidate can appear on several party lines.
  6. Adds up votes per county, House district and year, and writes midterms.csv with the columns
     fips, county, state, year, district, dem_votes, rep_votes, other_votes, total_votes, source
  7. Prints and saves a check report (midterms_report.md): districts found per state compared with
     the number of seats, uncontested districts, and rows that could not be placed on the map.

Usage (standard-library Python only):
    python build_midterms.py                 # 2018 and 2022, all states
    python build_midterms.py --states TX NY  # only some states (handy for testing)
"""
import argparse
import collections
import csv
import io
import json
import os
import re
import sys
import urllib.request
import zipfile

STATES = ["AL", "AK", "AZ", "AR", "CA", "CO", "CT", "DE", "FL", "GA", "HI", "ID", "IL", "IN", "IA", "KS",
          "KY", "LA", "ME", "MD", "MA", "MI", "MN", "MS", "MO", "MT", "NE", "NV", "NH", "NJ", "NM", "NY",
          "NC", "ND", "OH", "OK", "OR", "PA", "RI", "SC", "SD", "TN", "TX", "UT", "VT", "VA", "WA", "WV",
          "WI", "WY"]

MEDSL_FILES = {
    2018: "https://github.com/MEDSL/2018-elections-official/raw/HEAD/individual_states/2018-{st}-precinct-general.zip",
    2022: "https://github.com/MEDSL/2022-elections-official/raw/HEAD/individual_states/2022-{st}-local-precinct-general.zip",
}

# House seats per state: 2010 census apportionment (2012-2020 elections) and 2020 census (2022 on)
SEATS_2010 = dict(AL=7, AK=1, AZ=9, AR=4, CA=53, CO=7, CT=5, DE=1, FL=27, GA=14, HI=2, ID=2, IL=18, IN=9,
                  IA=4, KS=4, KY=6, LA=6, ME=2, MD=8, MA=9, MI=14, MN=8, MS=4, MO=8, MT=1, NE=3, NV=4, NH=2,
                  NJ=12, NM=3, NY=27, NC=13, ND=1, OH=16, OK=5, OR=5, PA=18, RI=2, SC=7, SD=1, TN=9, TX=36,
                  UT=4, VT=1, VA=11, WA=10, WV=3, WI=8, WY=1)
SEATS_2020 = dict(SEATS_2010, CA=52, CO=8, FL=28, IL=17, MI=13, MT=2, NY=26, NC=14, OH=15, OR=6, PA=17,
                  TX=38, WV=2)
SEATS = {2018: SEATS_2010, 2022: SEATS_2020}
assert sum(SEATS_2010.values()) == 435 and sum(SEATS_2020.values()) == 435

# Rows that count ballots rather than votes for a candidate
NOT_A_VOTE = re.compile(
    r"^(UNDER ?VOTES?|OVER ?VOTES?|BLANK.*|.*\bVOIDS?\b.*|PUBLIC COUNTER|ABSENTEE / MILITARY|AFFIDAVIT|"
    r"CAST VOTES|BALLOTS CAST|SPECIAL VOTES|TOTAL( VOTES)?|FEDERAL BALLOTS|TIMES BLANK VOTED|"
    r"REJECTED WRITE-INS?|UNQUALIFIED WRITE-INS?|REGISTERED VOTERS?|TOTAL BALLOTS)$")

ATLAS_URL = "https://cdn.jsdelivr.net/npm/us-atlas@3/counties-albers-10m.json"

# Official district-level results used to check the county numbers.
#  - 1976-2018: public on GitHub, downloaded automatically.
#  - 1976-2024 (needed for 2022): on Harvard Dataverse behind a short form, so download it yourself from
#    https://doi.org/10.7910/DVN/IG0UN2 and save it as data_cache/1976-2024-house.tab (or .csv).
REFERENCE_URL = "https://github.com/MEDSL/constituency-returns/raw/HEAD/1976-2018-house.csv"
REFERENCE_LOCAL = ["1976-2024-house.tab", "1976-2024-house.csv"]

# Differences from the official district totals above this (3% or 1,000 votes, whichever is larger)
# are listed in the report. Precinct files can differ slightly (late provisional ballots, rounding).
TOLERANCE_SHARE, TOLERANCE_VOTES = 0.03, 1000

# A district counts as uncontested if Democrats or Republicans got under 1% of its two-party vote:
# no candidate on the ballot, only a stray write-in labelled with the party (e.g. WI-02 2018: 29 votes).
# The map (results cell in index.html) uses the same rule.
UNCONTESTED_SHARE = 0.01


def download(url, cache_dir):
    """Download a file once and keep it in the cache folder."""
    os.makedirs(cache_dir, exist_ok=True)
    path = os.path.join(cache_dir, url.rsplit("/", 1)[-1])
    if not os.path.exists(path):
        print(f"  downloading {url.rsplit('/', 1)[-1]}", flush=True)
        req = urllib.request.Request(url, headers={"User-Agent": "midterm-map-builder"})
        with urllib.request.urlopen(req, timeout=300) as resp, open(path + ".part", "wb") as out:
            out.write(resp.read())
        os.replace(path + ".part", path)
    return path


def is_true(value):
    return str(value).strip().upper() == "TRUE"


def to_int(value):
    try:
        return int(float(value))
    except (TypeError, ValueError):
        return None


# Party labels that are wrong in the source, checked against official results:
# (year, state, candidate as written in the source) -> party
CORRECTIONS = {
    (2022, "WY", "LYNNETTE GREYBULL"): "DEMOCRAT",  # Democratic nominee, labelled LIBERTARIAN in the MEDSL file
}

# County codes in the source that differ from the map's (2017 Census) codes
FIPS_FIXES = {
    "46113": "46102",  # South Dakota: Shannon County was renamed Oglala Lakota County in 2015
    "36000": "29095",  # Missouri: Kansas City reports separately; it is placed in Jackson County, where most of
                       # the city is (its parts in Clay, Platte and Cass counties end up in Jackson too)
}


def clean_fips(value):
    n = to_int(value)
    if n is None or n <= 0:
        return None
    fips = f"{n:05d}"
    return FIPS_FIXES.get(fips, fips)


def clean_district(value):
    n = to_int(value)
    return f"{n:02d}" if n is not None else str(value).strip()


_atlas = {}


def load_atlas(cache_dir):
    """County and state names from the map file, plus a name -> FIPS lookup for files without codes."""
    if not _atlas:
        topo = json.load(open(download(ATLAS_URL, cache_dir), encoding="utf-8"))
        _atlas["counties"] = {g["id"]: g["properties"]["name"] for g in topo["objects"]["counties"]["geometries"]}
        _atlas["states"] = {g["id"]: g["properties"]["name"] for g in topo["objects"]["states"]["geometries"]}
        _atlas["by_name"] = {(fips[:2], name.upper()): fips for fips, name in _atlas["counties"].items()}
    return _atlas


def read_medsl_state(year, st, cache_dir):
    """Yield the U.S. House rows of one state's MEDSL file as dicts, in one standard layout."""
    path = download(MEDSL_FILES[year].format(st=st.lower()), cache_dir)
    by_name = load_atlas(cache_dir)["by_name"]
    with zipfile.ZipFile(path) as z:
        for name in z.namelist():
            if not name.endswith(".csv") or "__MACOSX" in name:
                continue
            with z.open(name) as fh:
                for row in csv.DictReader(io.TextIOWrapper(fh, encoding="utf-8", errors="replace")):
                    if row["office"].strip().upper() != "US HOUSE":  # Wisconsin 2018 writes "US House"
                        continue
                    if "party_simplified" not in row:  # older layout (Wisconsin 2018): one "party" column
                        party = row.get("party", "").strip().upper()
                        row["party_detailed"] = party
                        row["party_simplified"] = ("DEMOCRAT" if "DEMOCRAT" in party else
                                                   "REPUBLICAN" if "REPUBLICAN" in party else party)
                    if "county_fips" not in row:  # older layout: county name only
                        county = row.get("county", "").strip().upper().removesuffix(" COUNTY")
                        row["county_fips"] = by_name.get((row.get("state_fips", "").zfill(2), county), "")
                    row.setdefault("jurisdiction_fips", row.get("jurisdiction", ""))
                    party = row["party_simplified"].strip().upper()
                    detailed = row.get("party_detailed", "").strip().upper()
                    # e.g. Minnesota 2022: "DEMOCRATIC-FARMER-LABOR" is simplified to OTHER in the source
                    if party not in ("DEMOCRAT", "REPUBLICAN"):
                        if "DEMOCRAT" in detailed and "SOCIAL" not in detailed:
                            party = "DEMOCRAT"
                        elif "REPUBLICAN" in detailed:
                            party = "REPUBLICAN"
                    party = CORRECTIONS.get((year, st, row["candidate"].strip().upper()), party)
                    row["party_simplified"] = party
                    yield row


def process_state_year(year, st, cache_dir, problems):
    """Return {(fips, district): [dem, rep, other]} for one state and year."""
    rows = [r for r in read_medsl_state(year, st, cache_dir)
            if r["stage"].strip().upper() == "GEN" and not is_true(r["special"]) and r["state_po"] == st]
    if not rows:
        problems.append(f"{st} {year}: no regular U.S. House rows in the MEDSL file")
        return {}

    # 1. drop rows that are not votes for a candidate
    kept = []
    for r in rows:
        if r["party_simplified"] not in ("DEMOCRAT", "REPUBLICAN") and NOT_A_VOTE.match(r["candidate"].strip().upper()):
            continue
        kept.append(r)

    # 1b. some rows have no district (e.g. Washington 2022): take it from the same candidate's other rows
    candidate_district = collections.defaultdict(set)
    for r in kept:
        if r["district"].strip():
            candidate_district[r["candidate"]].add(r["district"])
    for r in kept:
        if not r["district"].strip() and len(candidate_district.get(r["candidate"], ())) == 1:
            r["district"] = next(iter(candidate_district[r["candidate"]]))
    no_district = sum(to_int(r["votes"]) or 0 for r in kept if not r["district"].strip())
    if no_district:
        problems.append(f"{st} {year}: {no_district:,} votes (write-ins and similar) have no district and are left out")
    kept = [r for r in kept if r["district"].strip()]

    # 2. avoid double counting: if a precinct/candidate/party line has a TOTAL row, use only that
    groups = collections.defaultdict(list)
    for r in kept:
        key = (r["county_fips"], r["jurisdiction_fips"], r["precinct"], r["district"], r["candidate"], r["party_detailed"])
        groups[key].append(r)
    rows = []
    for group in groups.values():
        totals = [r for r in group if r["mode"].strip().upper() == "TOTAL"]
        rows.extend(totals if totals else group)

    # 3. one party per candidate within a district (fusion voting: one person on several party lines).
    #    The candidate counts as Democrat or Republican depending on which of those two lines got
    #    more of their votes; this also survives the odd mislabelled row in the source.
    major_votes = collections.defaultdict(lambda: [0, 0])
    for r in rows:
        v = to_int(r["votes"]) or 0
        if r["party_simplified"] == "DEMOCRAT":
            major_votes[(r["district"], r["candidate"])][0] += v
        elif r["party_simplified"] == "REPUBLICAN":
            major_votes[(r["district"], r["candidate"])][1] += v

    def party_of(r):
        d, rep = major_votes.get((r["district"], r["candidate"]), (0, 0))
        if d == 0 and rep == 0:
            return 2
        return 0 if d >= rep else 1

    # 4. add up per county and district
    out = collections.defaultdict(lambda: [0, 0, 0])
    unplaced = 0
    for r in rows:
        votes = to_int(r["votes"])
        if votes is None or votes < 0:
            continue
        fips = clean_fips(r["county_fips"])
        if fips is None:
            unplaced += votes
            continue
        out[(fips, clean_district(r["district"]))][party_of(r)] += votes
    if unplaced:
        problems.append(f"{st} {year}: {unplaced:,} votes have no county code and are left out")
    return out


def load_reference(year, cache_dir):
    """Official totals per district: {(state, district): (dem, rep, unopposed)} or None if unavailable."""
    path = None
    for name in REFERENCE_LOCAL:
        if os.path.exists(os.path.join(cache_dir, name)):
            path = os.path.join(cache_dir, name)
    if path is None and year <= 2018:
        path = download(REFERENCE_URL, cache_dir)
    if path is None:
        return None
    text = open(path, "rb").read().decode("utf-8", errors="replace").lstrip("﻿")  # only numbers matter here
    first = text.split("\n", 1)[0]
    reader = csv.DictReader(io.StringIO(text), delimiter="\t" if first.count("\t") > first.count(",") else ",")
    lines = collections.defaultdict(lambda: [0, 0, 0, 0])  # (state, district, candidate) -> [D, R, other, no party]
    for r in reader:
        if str(r["year"]).strip() != str(year) or is_true(r.get("special")) or is_true(r.get("writein")):
            continue
        if str(r.get("stage", "gen")).strip().lower() != "gen":
            continue
        party = str(r.get("party", "")).strip().upper()
        if "DEMOCRAT" in party and "SOCIAL" not in party:
            i = 0
        elif "REPUBLICAN" in party:
            i = 1
        elif party in ("", "NA"):
            i = 3  # the reference sometimes has no party for a major candidate (e.g. AL-05 2018)
        else:
            i = 2
        votes = to_int(r["candidatevotes"]) or 0
        lines[(r["state_po"], clean_district(r["district"]), r["candidate"])][i] += votes
    out = {}
    for (st, district, _), (d, rep, other, unlabeled) in lines.items():
        tot = out.setdefault((st, district), [0, 0, False, 0])
        if d or rep:
            tot[0 if d >= rep else 1] += d + rep + other + unlabeled
            if d + rep + other + unlabeled <= 1:  # Florida-style: unopposed candidates are listed with 1 vote
                tot[2] = True
        else:
            tot[3] += unlabeled
    return {k: tuple(v) for k, v in out.items()}


def check_against_reference(st, year, districts, reference, problems):
    """Compare our district totals with the official ones.

    Only clear holes are dropped: a major party with no votes in our data where the official count has
    thousands (that would otherwise look like an uncontested race). Smaller differences are kept and
    reported, because the reference file has errors of its own (see the report). Returns districts to drop."""
    drop = set()
    official = {d: v for (s, d), v in reference.items() if s == st}

    # If the official totals are off from ours by the same factor in every district (e.g. California
    # 2018 in the 1976-2018 file is exactly doubled), the reference is wrong, not our numbers.
    ratios = [theirs / mine for d, (dem, rep, _, _) in official.items() if d in districts
              for mine, theirs in ((districts[d][0], dem), (districts[d][1], rep)) if mine > 0 and theirs > 0]
    if len(ratios) >= 3:
        mid = sorted(ratios)[len(ratios) // 2]
        if abs(mid - 1) > 0.25 and all(abs(r / mid - 1) < 0.02 for r in ratios):
            problems.append(f"{st} {year}: official totals are consistently {mid:.2f}x our precinct sums in every "
                            "district, so the reference file looks wrong for this state; not checked")
            return drop

    def far(mine, theirs):
        return abs(mine - theirs) > max(TOLERANCE_VOTES, TOLERANCE_SHARE * theirs)

    for district, (dem, rep, unopposed, unlabeled) in sorted(official.items()):
        ours = districts.get(district)
        if ours is None:
            if unopposed:
                problems.append(f"{st}-{district} {year}: unopposed, not on the ballot, so no county results")
            else:
                problems.append(f"{st}-{district} {year}: MISSING from the precinct file "
                                f"(official D {dem:,}, R {rep:,})")
            continue
        if unopposed:
            continue
        if unlabeled:
            # some official candidates have no party: only compare the two-party total
            if ours[0] + ours[1] == 0:
                problems.append(f"{st}-{district} {year}: DROPPED, no major-party votes in the precinct file")
                drop.add(district)
            elif far(ours[0] + ours[1], dem + rep + unlabeled):
                problems.append(f"{st}-{district} {year}: kept, D+R votes {ours[0] + ours[1]:,} vs official "
                                f"{dem + rep + unlabeled:,}")
            continue
        for label, mine, theirs in (("D", ours[0], dem), ("R", ours[1], rep)):
            if mine == 0 and theirs > TOLERANCE_VOTES:
                problems.append(f"{st}-{district} {year}: DROPPED, no {label} votes in the precinct file but "
                                f"{theirs:,} officially (would look uncontested)")
                drop.add(district)
                break
        else:
            diffs = [f"{label} {mine:,} vs official {theirs:,}" for label, mine, theirs
                     in (("D", ours[0], dem), ("R", ours[1], rep)) if far(mine, theirs)]
            if diffs:
                problems.append(f"{st}-{district} {year}: kept, but differs from official: {'; '.join(diffs)}")
    for district in list(districts):
        if district not in official:
            problems.append(f"{st}-{district} {year}: DROPPED, district not in the official results")
            drop.add(district)
    return drop


def build(years, states, cache_dir, out_path, report_path):
    atlas = load_atlas(cache_dir)
    county_names, state_names = atlas["counties"], atlas["states"]

    problems, report_rows, output, checked = [], [], [], {}
    for year in years:
        reference = load_reference(year, cache_dir)
        checked[year] = reference is not None
        if reference is None:
            problems.append(f"all states {year}: no official district totals available, so districts were not "
                            "checked (see REFERENCE_LOCAL in the script)")
        print(f"{year}:" + ("" if reference else " (no official totals to check against)"), flush=True)
        for st in states:
            data = process_state_year(year, st, cache_dir, problems)
            districts = collections.defaultdict(lambda: [0, 0, 0])
            for (fips, district), votes in data.items():
                for i in range(3):
                    districts[district][i] += votes[i]
            if reference is not None:
                drop = check_against_reference(st, year, districts, reference, problems)
                data = {k: v for k, v in data.items() if k[1] not in drop}
                for d in drop:
                    districts.pop(d, None)
            uncontested = sorted(d for d, v in districts.items()
                                 if min(v[0], v[1]) < UNCONTESTED_SHARE * (v[0] + v[1]))
            for d in uncontested:
                dem, rep, other = districts[d]
                if other > 0.25 * (dem + rep + other):
                    problems.append(f"{st}-{d} {year}: CHECK, counted as uncontested but other candidates got "
                                    f"{other / (dem + rep + other):.0%}; make sure no major-party candidate is "
                                    "mislabelled (add it to CORRECTIONS if so)")
            missing_fips = sorted({f for f, _ in data if f not in county_names})
            if missing_fips:
                problems.append(f"{st} {year}: county codes not on the map: {', '.join(missing_fips)}")
            seats = SEATS[year][st]
            if len(districts) != seats:
                problems.append(f"{st} {year}: {len(districts)} districts found, state has {seats} seats "
                                "(missing districts are often unopposed races that the state does not report)")
            report_rows.append((year, st, len(districts), seats, len(uncontested), len({f for f, _ in data})))
            for (fips, district), (dem, rep, other) in sorted(data.items()):
                output.append([fips, county_names.get(fips, ""), state_names.get(fips[:2], ""), year, district,
                               dem, rep, other, dem + rep + other, "MEDSL"])
            print(f"  {st}: {len(districts)}/{seats} districts, {len(uncontested)} uncontested", flush=True)

    with open(out_path, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["fips", "county", "state", "year", "district", "dem_votes", "rep_votes", "other_votes",
                    "total_votes", "source"])
        w.writerows(output)

    lines = ["# midterms.csv build report", "",
             f"Built by `build_midterms.py` from MEDSL precinct returns for {', '.join(map(str, years))}.",
             "Checked against official district totals: " +
             ", ".join(f"{y} {'yes' if checked[y] else 'NO'}" for y in years) + ".", "",
             "## Problems to know about", ""]
    lines += [f"- {p}" for p in problems] or ["- none"]
    lines += ["", "## Per state", "", "| Year | State | Districts found | Seats | Uncontested districts | Counties |",
              "|---|---|---|---|---|---|"]
    lines += [f"| {y} | {s} | {d} | {seats} | {u} | {c} |" for y, s, d, seats, u, c in report_rows]
    open(report_path, "w", encoding="utf-8", newline="\n").write("\n".join(lines) + "\n")

    print(f"\nWrote {out_path} ({len(output):,} rows) and {report_path}.")
    print(f"{len(problems)} problem(s):")
    for p in problems:
        print("  -", p)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--years", nargs="*", type=int, default=sorted(MEDSL_FILES), help="years (2018, 2022)")
    ap.add_argument("--states", nargs="*", default=STATES, help="state abbreviations")
    ap.add_argument("--cache", default="data_cache", help="folder for downloaded files")
    ap.add_argument("--out", default="midterms.csv")
    ap.add_argument("--report", default="midterms_report.md")
    args = ap.parse_args()
    bad = [y for y in args.years if y not in MEDSL_FILES]
    if bad:
        sys.exit(f"No source set up yet for {bad}; available: {sorted(MEDSL_FILES)}")
    build(args.years, [s.upper() for s in args.states], args.cache, args.out, args.report)
