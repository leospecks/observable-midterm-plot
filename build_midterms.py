"""
Download real U.S. House midterm results and turn them into midterms.csv for the map.

Sources
  - 2018, 2022: MIT Election Data + Science Lab (MEDSL) precinct returns
        github.com/MEDSL/2018-elections-official, github.com/MEDSL/2022-elections-official
  - 2002, 2006, 2010, 2014: Paul Heideman's county-level results, v1.0.0 (doi.org/10.5281/zenodo.22976553),
        used for a state when at least half its districts match the official totals
    (2002 is only used as the comparison year for the 2006 swing.)
  - 2002-2014 where Heideman doesn't match, and 2026: OpenElections, official results collected by volunteers
        github.com/openelections/openelections-data-XX (one repository per state), and the older,
        standardised github.com/openelections/openelections-results-XX (fills MD, NC, VA, WI, FL, ...)
  - 2018, 2022: districts missing from the MEDSL files or far from the official totals are taken from
        Heideman, then OpenElections, where they match (e.g. Indiana 2022, New York 2018, Michigan 2022).
  - 2026: MEDSL Parquet files (github.com/MEDSL/2026-elections-official) for states OpenElections lacks;
        reading them needs duckdb or pyarrow (optional, `pip install duckdb`), everything else is standard library.

Official district totals used for checking
  - 2002-2014: MEDSL 1976-2018 file (github.com/MEDSL/constituency-returns)
  - 2018, 2022: the FEC's "Federal Elections" results (fec.gov), downloaded automatically
  - 2026: none yet

What the script does
  1. Downloads the source files once (cached in data_cache/).
  2. Keeps only regular general-election U.S. House rows, in one standard layout.
  3. Drops rows that are not votes for a candidate (undervotes, blank ballots, "PUBLIC COUNTER", ...).
  4. Avoids double counting where a state reports each voting method *and* a TOTAL.
  5. Gives each candidate one party: Democrat or Republican depending on which of those two party
     lines got more of their votes (New York and Connecticut list one person on several lines).
  6. Adds up votes per county, House district and year.
  7. Checks each district against official district totals (see below; all downloaded automatically).
     OpenElections states can have several candidate files per year (a county summary, a precinct
     file, one file per county); the script tries them in turn and keeps the one that matches the
     official totals.
  8. Writes midterms.csv
        fips, county, state, year, district, dem_votes, rep_votes, other_votes, total_votes, source
     and a check report, midterms_report.md.

Usage (standard-library Python only):
    python build_midterms.py                          # every year and state
    python build_midterms.py --years 2014 --states TX # only some (handy for testing)

A GitHub token avoids GitHub's limit of 60 API requests per hour when listing OpenElections files;
the script uses the GITHUB_TOKEN environment variable or the GitHub CLI login (`gh auth token`).
"""
import argparse
import collections
import csv
import io
import json
import os
import re
import difflib
import subprocess
import sys
import unicodedata
import urllib.request
import xml.etree.ElementTree as ET
import zipfile

STATES = ["AL", "AK", "AZ", "AR", "CA", "CO", "CT", "DE", "FL", "GA", "HI", "ID", "IL", "IN", "IA", "KS",
          "KY", "LA", "ME", "MD", "MA", "MI", "MN", "MS", "MO", "MT", "NE", "NV", "NH", "NJ", "NM", "NY",
          "NC", "ND", "OH", "OK", "OR", "PA", "RI", "SC", "SD", "TN", "TX", "UT", "VT", "VA", "WA", "WV",
          "WI", "WY"]
YEARS = [2002, 2006, 2010, 2014, 2018, 2022, 2026]

MEDSL_FILES = {
    2018: "https://github.com/MEDSL/2018-elections-official/raw/HEAD/individual_states/2018-{st}-precinct-general.zip",
    2022: "https://github.com/MEDSL/2022-elections-official/raw/HEAD/individual_states/2022-{st}-local-precinct-general.zip",
}
# 2026: MEDSL publishes Parquet files as states certify (see medsl_parquet_csv); used where OpenElections has nothing
MEDSL_PARQUET = {2026: "https://github.com/MEDSL/2026-elections-official/raw/HEAD/individual_states/{name}"}
MEDSL_PARQUET_LIST = {2026: "https://api.github.com/repos/MEDSL/2026-elections-official/contents/individual_states"}
# (2018 and 2022 OpenElections files only fill districts the MEDSL files lack, see fill_from_openelections)
OPENELECTIONS_DATES = {2002: "20021105", 2006: "20061107", 2010: "20101102", 2014: "20141104", 2018: "20181106",
                       2022: "20221108", 2026: "20261103"}

# House seats per state after the 2000, 2010 and 2020 censuses
SEATS_2000 = dict(AL=7, AK=1, AZ=8, AR=4, CA=53, CO=7, CT=5, DE=1, FL=25, GA=13, HI=2, ID=2, IL=19, IN=9,
                  IA=5, KS=4, KY=6, LA=7, ME=2, MD=8, MA=10, MI=15, MN=8, MS=4, MO=9, MT=1, NE=3, NV=3, NH=2,
                  NJ=13, NM=3, NY=29, NC=13, ND=1, OH=18, OK=5, OR=5, PA=19, RI=2, SC=6, SD=1, TN=9, TX=32,
                  UT=3, VT=1, VA=11, WA=9, WV=3, WI=8, WY=1)
SEATS_2010 = dict(SEATS_2000, AZ=9, FL=27, GA=14, IL=18, IA=4, LA=6, MA=9, MI=14, MO=8, NV=4, NJ=12, NY=27,
                  OH=16, PA=18, SC=7, TX=36, UT=4, WA=10)
SEATS_2020 = dict(SEATS_2010, CA=52, CO=8, FL=28, IL=17, MI=13, MT=2, NY=26, NC=14, OH=15, OR=6, PA=17,
                  TX=38, WV=2)
SEATS = {2002: SEATS_2000, 2006: SEATS_2000, 2010: SEATS_2000, 2014: SEATS_2010, 2018: SEATS_2010,
         2022: SEATS_2020, 2026: SEATS_2020}
assert all(sum(s.values()) == 435 for s in (SEATS_2000, SEATS_2010, SEATS_2020))

STATE_FIPS = {
    "AL": "01", "AK": "02", "AZ": "04", "AR": "05", "CA": "06", "CO": "08", "CT": "09", "DE": "10",
    "FL": "12", "GA": "13", "HI": "15", "ID": "16", "IL": "17", "IN": "18", "IA": "19", "KS": "20",
    "KY": "21", "LA": "22", "ME": "23", "MD": "24", "MA": "25", "MI": "26", "MN": "27", "MS": "28",
    "MO": "29", "MT": "30", "NE": "31", "NV": "32", "NH": "33", "NJ": "34", "NM": "35", "NY": "36",
    "NC": "37", "ND": "38", "OH": "39", "OK": "40", "OR": "41", "PA": "42", "RI": "44", "SC": "45",
    "SD": "46", "TN": "47", "TX": "48", "UT": "49", "VT": "50", "VA": "51", "WA": "53", "WV": "54",
    "WI": "55", "WY": "56",
}

# Rows that count ballots rather than votes for a candidate
NOT_A_VOTE = re.compile(
    r"^(UNDER ?VOTES?|OVER ?VOTES?|BLANK.*|.*\bVOIDS?\b.*|PUBLIC COUNTER|ABSENTEE / MILITARY|AFFIDAVIT|"
    r"CAST VOTES|BALLOTS CAST|SPECIAL VOTES|TOTALS?( VOTES)?|FEDERAL BALLOTS|TIMES BLANK VOTED|TIMES COUNTED|"
    r"REJECTED WRITE-INS?|UNQUALIFIED WRITE-INS?|REGISTERED VOTERS?|TOTAL BALLOTS( CAST)?|TOTAL VOTES CAST|"
    r"BALLOTS|VOTERS|TURNOUT|NO CANDIDATE)$")

ATLAS_URL = "https://cdn.jsdelivr.net/npm/us-atlas@3/counties-albers-10m.json"
# Census name lists, used to turn the county and town names in OpenElections files into FIPS codes
CENSUS_COUNTIES_URL = "https://www2.census.gov/geo/docs/reference/codes2020/national_county2020.txt"
CENSUS_TOWNS_URL = "https://www2.census.gov/geo/docs/reference/codes2020/national_cousub2020.txt"

# Official district-level results used to check the county numbers, all downloaded automatically.
#  - 2002-2014: MEDSL's 1976-2018 file on GitHub.
#  - 2018 and 2022: the FEC's official results ("Federal Elections" xlsx, read with the standard library).
#    Used for 2018 too, because the MEDSL file has errors there (every California count doubled, Maryland
#    too low). MEDSL's newer 1976-2024 file sits behind a form on Harvard Dataverse, so it is not used.
REFERENCE_URL = "https://github.com/MEDSL/constituency-returns/raw/HEAD/1976-2018-house.csv"
FEC_URL = "https://www.fec.gov/resources/cms-content/documents/federalelections{year}.xlsx"
FEC_YEARS = (2018, 2022)
# Known errors in the reference files themselves: (year, state) -> reason; those state-years are not checked
REFERENCE_ERRORS = {}

# Differences from the official district totals above this (3% or 1,000 votes, whichever is larger)
# are listed in the report. Precinct files can differ slightly (late provisional ballots, rounding).
TOLERANCE_SHARE, TOLERANCE_VOTES = 0.03, 1000

# A district counts as uncontested if Democrats or Republicans got under 1% of its two-party vote:
# no candidate on the ballot, only a stray write-in labelled with the party (e.g. WI-02 2018: 29 votes).
# The map (results cell in index.html) uses the same rule.
UNCONTESTED_SHARE = 0.01

# Party labels that are wrong in the source, checked against official results:
# (year, state, candidate as written in the source) -> party
CORRECTIONS = {
    (2022, "WY", "LYNNETTE GREYBULL"): "DEMOCRAT",  # Democratic nominee, labelled LIBERTARIAN in the MEDSL file
}

# County codes in the sources that differ from the map's (2017 Census) codes
FIPS_FIXES = {
    "46113": "46102",  # South Dakota: Shannon County was renamed Oglala Lakota County in 2015
    "36000": "29095",  # Missouri: Kansas City reports separately; it is placed in Jackson County, where most of
                       # the city is (its parts in Clay, Platte and Cass counties end up in Jackson too)
    "51515": "51019",  # Virginia: Bedford city became part of Bedford County in 2013
}
# County names in OpenElections files that are not in the 2020 Census list
NAME_FIXES = {
    ("46", "SHANNON"): "46102",       # renamed Oglala Lakota
    ("29", "KANSASCITY"): "29095",    # Kansas City, see FIPS_FIXES
}


# ---------------------------------------------------------------------------- helpers

def download(url, cache_dir, name=None):
    """Download a file once and keep it in the cache folder."""
    path = os.path.join(cache_dir, name or url.rsplit("/", 1)[-1])
    if not os.path.exists(path):
        os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
        print(f"  downloading {url.rsplit('/', 1)[-1]}", flush=True)
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (midterm-map-builder)"})
        with urllib.request.urlopen(req, timeout=300) as resp, open(path + ".part", "wb") as out:
            while chunk := resp.read(1 << 20):
                out.write(chunk)
        os.replace(path + ".part", path)
    return path


def is_true(value):
    return str(value).strip().upper() == "TRUE"


def to_int(value):
    try:
        return int(float(str(value).replace(",", "").strip()))
    except (TypeError, ValueError):
        return None


def clean_fips(value):
    n = to_int(value)
    if n is None or n <= 0:
        return None
    fips = f"{n:05d}"
    return FIPS_FIXES.get(fips, fips)


def clean_district(value):
    text = str(value).strip().upper()
    if text in ("AT-LARGE", "AT LARGE", "AL"):
        return "00"
    n = to_int(text)
    return f"{n:02d}" if n is not None else text


def simplify_party(value):
    """'Democratic Party', 'DEM', 'DFL', 'Democratic-Farmer-Labor' -> DEMOCRAT; 'REP + TRP' (New York fusion
    label), 'Republican Party', 'GOP' -> REPUBLICAN; anything else is returned as it is."""
    p = str(value).strip().upper()
    words = set(re.findall(r"[A-Z]+", p))
    if p in ("D", "DFL") or (any(w.startswith("DEM") or w == "DFL" for w in words)
                             and not words & {"SOCIAL", "SOCIALIST"}):
        return "DEMOCRAT"
    if p == "R" or any(w in ("REP", "GOP") or w.startswith("REPUB") for w in words):
        return "REPUBLICAN"
    return p


def name_key(name):
    """Normalise a place name for matching: 'St. Mary's' and 'Saint Marys' both become 'STMARYS'."""
    text = unicodedata.normalize("NFKD", str(name)).encode("ascii", "ignore").decode().upper()
    text = re.sub(r"\bSAINT\b", "ST", text).replace("&", " AND ")
    return re.sub(r"[^A-Z]", "", text)


def github_token():
    if os.environ.get("GITHUB_TOKEN"):
        return os.environ["GITHUB_TOKEN"]
    try:
        return subprocess.run(["gh", "auth", "token"], capture_output=True, text=True, timeout=20).stdout.strip() or None
    except (OSError, subprocess.SubprocessError):
        return None


# ---------------------------------------------------------------------------- place names -> FIPS

_places = {}


def load_places(cache_dir):
    """Map file names plus Census lookups: (state FIPS, name key) -> county FIPS, for counties and towns."""
    if _places:
        return _places
    topo = json.load(open(download(ATLAS_URL, cache_dir), encoding="utf-8"))
    _places["counties"] = {g["id"]: g["properties"]["name"] for g in topo["objects"]["counties"]["geometries"]}
    _places["states"] = {g["id"]: g["properties"]["name"] for g in topo["objects"]["states"]["geometries"]}

    # counties: "St. Louis County" and "St. Louis city" both exist, so the bare name prefers the county
    county_suffixes = (" County", " Parish", " Borough", " Census Area", " City and Borough", " Municipality")
    by_name, ranks = {}, {}
    with open(download(CENSUS_COUNTIES_URL, cache_dir), encoding="latin-1") as f:
        for r in csv.DictReader(f, delimiter="|"):
            fips, name = r["STATEFP"] + r["COUNTYFP"], r["COUNTYNAME"]
            keys = [(name_key(name), 0)]
            for suffix in county_suffixes:
                if name.endswith(suffix):
                    keys.append((name_key(name[: -len(suffix)]), 1))
            if name.endswith(" city"):
                keys.append((name_key(name[:-5]), 2))
            for key, rank in keys:
                k = (r["STATEFP"], key)
                if k not in ranks or rank < ranks[k]:
                    by_name[k], ranks[k] = FIPS_FIXES.get(fips, fips), rank
    by_name.update(NAME_FIXES)
    _places["county_by_name"] = by_name

    # towns (New England reports by town): name -> county, skipping names that occur in two counties
    towns = collections.defaultdict(set)
    town_suffix = re.compile(r" (town|city|plantation|township|gore|grant|location|purchase|village)$", re.I)
    with open(download(CENSUS_TOWNS_URL, cache_dir), encoding="latin-1") as f:
        for r in csv.DictReader(f, delimiter="|"):
            if r["STATEFP"] in ("09", "23", "25", "33", "44", "50"):
                bare = r["COUSUBNAME"]
                while town_suffix.search(bare):
                    bare = town_suffix.sub("", bare)  # "Barnstable Town city" -> "Barnstable"
                for name in {r["COUSUBNAME"], bare}:
                    towns[(r["STATEFP"], name_key(name))].add(r["STATEFP"] + r["COUNTYFP"])
    _places["town_by_name"] = {k: next(iter(v)) for k, v in towns.items() if len(v) == 1}
    _places["fuzzy"], _places["fuzzy_log"] = {}, []
    return _places


TOWN_ABBREVIATIONS = [(r"^N\.?\s", "NORTH "), (r"^S\.?\s", "SOUTH "), (r"^E\.?\s", "EAST "), (r"^W\.?\s", "WEST "),
                      (r"^MT\.?\s", "MOUNT "), (r"^FT\.?\s", "FORT ")]


def town_county_fips(state_fips, name, places):
    """County of a New England town, e.g. 'N. Andover' -> Essex County, MA; 'Manchester - Ward 1' -> Hillsborough."""
    text = re.sub(r"\s*-?\s*\bWARD\b.*$", "", str(name).strip().upper())
    for pattern, full in TOWN_ABBREVIATIONS:
        text = re.sub(pattern, full, text)
    return places["town_by_name"].get((state_fips, name_key(text)))


def county_fips_from_name(state_fips, name, places, similar=True):
    """County FIPS from a name such as 'St. Louis City', 'County of Hawaii' or 'Lewis & Clark'.
    If nothing matches exactly, a very similar name is accepted (e.g. the typo 'LaPort' -> LaPorte, or
    'Gd. Traverse' -> Grand Traverse); those matches are listed in the report."""
    key = name_key(name)
    if not key:
        return None
    for k in (key, re.sub(r"(COUNTY|PARISH)$", "", key), re.sub(r"^(CITYAND)?COUNTYOF", "", key)):
        if (state_fips, k) in places["county_by_name"]:
            return places["county_by_name"][(state_fips, k)]
    if not similar:
        return None
    if (state_fips, key) not in places["fuzzy"]:
        candidates = [k for (s, k) in places["county_by_name"] if s == state_fips]
        close = difflib.get_close_matches(re.sub(r"(COUNTY|PARISH)$", "", key), candidates, n=1, cutoff=0.85)
        fips = places["county_by_name"][(state_fips, close[0])] if close else None
        places["fuzzy"][(state_fips, key)] = fips
        if fips:
            places["fuzzy_log"].append(f"'{name}' -> {places['counties'].get(fips, close[0])} ({fips})")
    return places["fuzzy"][(state_fips, key)]


# ---------------------------------------------------------------------------- MEDSL (2018, 2022)

def is_subtotal_precinct(precinct, county, state_fips=None, places=None):
    """Subtotal rows listed as precincts: 'TOTAL', 'COUNTY TOTAL', 'District 1 Totals', 'District Totals',
    'Camden Totals' (also under another county: 'Ocean Totals' in Monmouth, New Jersey 2022),
    'Mackinac County Michigan - Total'. Real precincts can end in TOTAL ('WINSLOW W2 D1 TOTAL' and
    'CHERRY HILL MAIL-IN BALLOT TOTAL' in New Jersey 2018), so only these exact forms count."""
    p = re.sub(r"\s+", " ", str(precinct or "")).strip().upper()
    c = re.sub(r"\s+", " ", str(county or "")).strip().upper()
    if re.fullmatch(r"(COUNTY |GRAND |STATE )?TOTALS?|DISTRICT( \d+)? TOTALS?|.*\bCOUNTY\b.*- ?TOTALS?", p):
        return True
    if c and p in (f"{c} TOTAL", f"{c} TOTALS", f"{c} COUNTY TOTAL", f"{c} COUNTY TOTALS"):
        return True
    m = re.fullmatch(r"(.+?)( COUNTY)? TOTALS?", p)
    return bool(m and state_fips and places and county_fips_from_name(state_fips, m.group(1), places, similar=False))


def medsl_csv_files(path):
    """Text streams of a MEDSL zip (every CSV inside) or of a single CSV file."""
    if path.lower().endswith(".csv"):
        with open(path, encoding="utf-8", errors="replace", newline="") as f:
            yield f
        return
    with zipfile.ZipFile(path) as z:
        for name in z.namelist():
            if name.endswith(".csv") and "__MACOSX" not in name:
                with z.open(name) as fh:
                    yield io.TextIOWrapper(fh, encoding="utf-8", errors="replace")


def medsl_parquet_csv(year, st, cache_dir, problems):
    """MEDSL 2026 publishes Parquet files, which the standard library cannot read. Returns a CSV copy:
    data_cache/medsl2026/xx26.csv if it is there, else converted with duckdb or pyarrow if one is
    installed (pip install duckdb). Returns None if MEDSL has no file for the state or it cannot be read."""
    folder = os.path.join(cache_dir, f"medsl{year}")
    csv_path = os.path.join(folder, f"{st.lower()}{year % 100:02d}.csv")
    if os.path.exists(csv_path):
        return csv_path
    listing = os.path.join(cache_dir, "oe_trees", f"medsl{year}.json")
    if not os.path.exists(listing):
        os.makedirs(os.path.dirname(listing), exist_ok=True)
        token = github_token()
        req = urllib.request.Request(MEDSL_PARQUET_LIST[year], headers={
            "User-Agent": "midterm-map-builder", **({"Authorization": f"Bearer {token}"} if token else {})})
        with urllib.request.urlopen(req, timeout=60) as resp, open(listing, "w", encoding="utf-8") as out:
            out.write(resp.read().decode("utf-8"))
    names = {item["name"] for item in json.load(open(listing, encoding="utf-8"))}
    name = f"{st.lower()}{year % 100:02d}.parquet"
    if name not in names:
        return None
    parquet = download(MEDSL_PARQUET[year].format(name=name), cache_dir, os.path.join(f"medsl{year}", name))
    try:
        import duckdb  # optional
        duckdb.sql(f"COPY (SELECT * FROM '{parquet}') TO '{csv_path}' (HEADER)")
    except ImportError:
        try:
            import pyarrow.csv, pyarrow.parquet  # optional
            pyarrow.csv.write_csv(pyarrow.parquet.read_table(parquet), csv_path)
        except ImportError:
            problems.append(f"{st} {year}: MEDSL has a Parquet file, but reading it needs duckdb or pyarrow "
                            "(pip install duckdb), or a CSV copy saved as " + csv_path)
            return None
    return csv_path


def read_medsl_state(year, st, cache_dir, path=None):
    """Yield the U.S. House rows of one state's MEDSL file as dicts, in one standard layout."""
    path = path or download(MEDSL_FILES[year].format(st=st.lower()), cache_dir)
    places = load_places(cache_dir)
    for fh in medsl_csv_files(path):
        for row in csv.DictReader(fh):
            if row["office"].strip().upper() != "US HOUSE":  # Wisconsin 2018 writes "US House"
                continue
            if row["stage"].strip().upper() != "GEN" or is_true(row["special"]) or row["state_po"] != st:
                continue
            # subtotal rows next to the precincts (New Jersey 2022 "Camden Totals", "District 1 Totals";
            # Idaho 2022 "COUNTY TOTAL") would count those votes twice or three times
            if is_subtotal_precinct(row.get("precinct"), row.get("county_name"), STATE_FIPS[st], places):
                continue
            if "party_simplified" not in row:  # older layout (Wisconsin 2018): one "party" column
                row["party_detailed"] = row["party_simplified"] = row.get("party", "")
            if "county_fips" not in row:  # older layout: county name only
                row["county_fips"] = county_fips_from_name(STATE_FIPS[st], row.get("county", ""), places) or ""
            row.setdefault("jurisdiction_fips", row.get("jurisdiction", ""))
            party = simplify_party(row["party_simplified"])
            detailed = simplify_party(row.get("party_detailed", ""))
            # e.g. Minnesota 2022: "DEMOCRATIC-FARMER-LABOR" is simplified to OTHER in the source
            if party not in ("DEMOCRAT", "REPUBLICAN") and detailed in ("DEMOCRAT", "REPUBLICAN"):
                party = detailed
            # a write-in candidate counts as "other" even if a party is given (e.g. WI-08 2022: a write-in
            # Democrat with 1.4% would make the uncontested seat look contested); official totals do the same
            if is_true(row.get("writein")):
                party = "WRITE-IN"
            row["party_simplified"] = CORRECTIONS.get((year, st, row["candidate"].strip().upper()), party)
            yield row


# ---------------------------------------------------------------------------- OpenElections (2002-2014, 2026)

HOUSE_OFFICE = re.compile(r"\b(u\.?\s?s\.?|united states)\s*(house|rep|congress)|congress|^\s*representative\s*$|"
                          r"^\s*us\s*house", re.I)
STATE_OFFICE = re.compile(r"state (house|rep|senate)|delegates|assembly|legislat|senat", re.I)
LEVEL_WORDS = {"county", "precinct", "town", "ward", "municipality", "parish", "state"}
OTHER_OFFICE_FILE = re.compile(r"governor|senate|attorney|secretary|treasurer|auditor|controller|comptroller|"
                               r"commissioner|delegates|state_house|assembly|judge|justice|superintendent|"
                               r"board|proposition|amendment|lieutenant|insurance|equalization|special", re.I)
HOUSE_FILE = re.compile(r"(us_house|u_s_house|congress|us_rep|united_states_rep|__house(__|\.))", re.I)
TOTAL_ROW = re.compile(r"^\s*(county\s+)?(grand\s+)?totals?\s*:?\s*$|^\s*totals?\b|^\s*state(wide)?\s*$", re.I)


def column(header, *names):
    for n in names:
        if n in header:
            return n
    return None


def openelections_files(st, year, cache_dir):
    """All of a state's general-election CSV files for a midterm, from the repository's file list."""
    path = os.path.join(cache_dir, "oe_trees", f"{st.lower()}.json")
    if not os.path.exists(path):
        os.makedirs(os.path.dirname(path), exist_ok=True)
        token = github_token()
        req = urllib.request.Request(
            f"https://api.github.com/repos/openelections/openelections-data-{st.lower()}/git/trees/HEAD?recursive=1",
            headers={"User-Agent": "midterm-map-builder", **({"Authorization": f"Bearer {token}"} if token else {})})
        with urllib.request.urlopen(req, timeout=60) as resp, open(path, "w", encoding="utf-8") as out:
            out.write(resp.read().decode("utf-8"))
    tree = json.load(open(path, encoding="utf-8")).get("tree", [])
    date = OPENELECTIONS_DATES[year]
    return [t["path"] for t in tree if t["type"] == "blob" and t["path"].lower().endswith(".csv")
            and re.search(rf"(^|/){date}__{st.lower()}__general", t["path"], re.I)]


def openelections_attempts(files):
    """Ways to read a state-year, best first: one statewide file at a time (county level before
    precinct level), then all the one-file-per-county files together."""
    statewide, per_county, house_files = [], [], []
    for p in files:
        name = os.path.basename(p).lower()
        extra = name.rsplit(".", 1)[0].split("__")[3:]
        if HOUSE_FILE.search(name) and not OTHER_OFFICE_FILE.search(name):
            house_files.append(p)
        elif all(e.replace("-level", "").replace("_level", "") in LEVEL_WORDS for e in extra):
            statewide.append(p)
        elif not OTHER_OFFICE_FILE.search(name):
            per_county.append(p)
    order = {"county": 0, "": 1, "parish": 1, "town": 2, "municipality": 2, "precinct": 3, "ward": 4}
    statewide.sort(key=lambda p: order.get((os.path.basename(p).lower().rsplit(".", 1)[0].split("__")[3:] or [""])[-1]
                                           .replace("-level", "").replace("_level", ""), 5))
    attempts = [(os.path.basename(p), [p]) for p in statewide]
    if house_files:  # e.g. Iowa 2010: one U.S. House file per district, read together
        attempts.insert(0, (house_files[0] if len(house_files) == 1 else f"{len(house_files)} U.S. House files",
                            house_files))
    if per_county:
        attempts.append((f"{len(per_county)} per-county files", per_county))
    return attempts


def read_openelections(st, year, paths, cache_dir, unmatched):
    """Yield the U.S. House rows of OpenElections files in the standard layout used for MEDSL."""
    places = load_places(cache_dir)
    sfips = STATE_FIPS[st]
    one_seat = SEATS[year][st] == 1
    for path in paths:
        local = download(f"https://raw.githubusercontent.com/openelections/openelections-data-{st.lower()}/HEAD/{path}",
                         cache_dir, os.path.join("openelections", st.lower(), path))
        # a per-county file names the county (or town) in the file name, e.g. 20021105__nv__general__clark.csv
        name_parts = [p for p in os.path.basename(path).lower().rsplit(".", 1)[0].split("__")[3:] if p not in LEVEL_WORDS]
        file_place = name_parts[0].replace("_", " ") if name_parts else None
        with open(local, encoding="utf-8-sig", errors="replace", newline="") as f:
            reader = csv.DictReader(f)
            if not reader.fieldnames:
                continue
            reader.fieldnames = [h.strip().lower() for h in reader.fieldnames]
            h = set(reader.fieldnames)
            c_office = column(h, "office", "officename", "office_name", "race", "contest")
            c_district = column(h, "district")
            c_party = column(h, "party", "partyname", "party_name", "partycode")
            c_candidate = column(h, "candidate", "ballotname", "candidate_name", "name")
            c_votes = column(h, "votes", "total_votes", "votes_total", "total", "vote_total")
            # no total column (e.g. Georgia 2014): add up the per-method columns instead
            method_cols = [] if c_votes else [c for c in reader.fieldnames if c.endswith("_votes") or c in (
                "election_day", "absentee", "early_votes", "early_voting", "provisional", "polling", "mail")]
            c_county = column(h, "county", "county_name", "parish")
            c_jurisdiction = column(h, "jurisdiction")
            c_town = column(h, "town", "municipality", "city")
            c_precinct = column(h, "precinct", "ward", "election_district", "precinct_name")
            c_level = column(h, "reporting_level")
            if not (c_office and (c_votes or method_cols) and (c_candidate or "lastname" in h)):
                continue
            house_rows = [r for r in reader if HOUSE_OFFICE.search(r.get(c_office) or "")
                          and not STATE_OFFICE.search(r.get(c_office) or "")]
            if c_level:
                # files that mark each row's level (e.g. Arkansas 2002: contest, county and precinct rows):
                # keep a single level, county if there is one, so nothing is counted twice
                levels = {(r.get(c_level) or "").strip().lower() for r in house_rows}
                keep = "county" if "county" in levels else "precinct" if "precinct" in levels else None
                if keep:
                    house_rows = [r for r in house_rows if (r.get(c_level) or "").strip().lower() == keep]
            for r in house_rows:
                office = r.get(c_office) or ""
                precinct = (r.get(c_precinct) or "") if c_precinct else ""
                if TOTAL_ROW.match(precinct):
                    continue
                # where is this row? county column, then a county-named jurisdiction, town, or file name
                fips, place = None, ""
                for col in (c_county, c_jurisdiction):
                    if col and (r.get(col) or "").strip():
                        place = r[col].strip()
                        # exact county name; else a town name in the county column (e.g. Rhode Island 2010);
                        # else the most similar county name
                        fips = (county_fips_from_name(sfips, place, places, similar=False)
                                or town_county_fips(sfips, place, places)
                                or county_fips_from_name(sfips, place, places))
                        if fips:
                            break
                if not fips and c_town and (r.get(c_town) or "").strip():
                    place = r[c_town].strip()
                    fips = town_county_fips(sfips, place, places)
                if not fips and file_place and not place:
                    place = file_place
                    fips = (county_fips_from_name(sfips, file_place, places)
                            or town_county_fips(sfips, file_place, places))
                if TOTAL_ROW.match(place):
                    continue
                candidate = (r.get(c_candidate) if c_candidate else
                             f"{r.get('firstname', '')} {r.get('lastname', '')}").strip()
                votes = (to_int(r.get(c_votes)) if c_votes else
                         sum(to_int(r.get(c)) or 0 for c in method_cols))
                if not fips:
                    if votes and not NOT_A_VOTE.match(candidate.upper()):
                        unmatched[place or "(blank)"] += votes
                    continue
                district = (r.get(c_district) or "") if c_district else ""
                if one_seat:
                    district = "00"
                elif not re.search(r"\d", district):
                    # "District 3", "3rd Congressional District", or "US House 3" (Connecticut 2006)
                    m = re.search(r"(?:district|dist\.?)\s*(?:no\.?|#)?\s*(\d+)|(\d+)(?:st|nd|rd|th)?\s+(?:congressional\s+)?district|"
                                  r"(?:house|congress|representative)\s+(\d+)\s*$", office, re.I)
                    district = (m.group(1) or m.group(2) or m.group(3)) if m else ""
                else:
                    district = re.search(r"\d+", district).group(0)
                party = simplify_party(r.get(c_party, "") if c_party else "")
                party = CORRECTIONS.get((year, st, candidate.upper()), party)
                yield {"county_fips": fips, "jurisdiction_fips": place, "precinct": precinct, "district": district,
                       "candidate": candidate, "party_detailed": party, "party_simplified": party,
                       "mode": "", "votes": votes if votes is not None else ""}


# ---------------------------------------------------------------------------- OpenElections results repos

# Older, standardised OpenElections output (github.com/openelections/openelections-results-XX): one layout
# for every state, with an OCD division id per row (e.g. ocd-division/country:us/state:va/place:alexandria).
# These fill states whose openelections-data-XX repo has nothing for a year (MD, NC, VA, WI, ...).
RESULTS_REPOS = {"AZ", "FL", "IA", "IL", "LA", "MD", "MO", "MS", "MT", "NC", "NV", "OR", "PA", "TX", "VA", "WA",
                 "WI", "WV", "WY"}
RESULTS_HOUSE_OFFICE = re.compile(r"^\s*house\s*$", re.I)  # Wisconsin writes just "House" (its state house is the Assembly)
RESULTS_STATE_OFFICE = re.compile(r"^\s*nc\s+house|\bstate\b|deleg|assembl|senat", re.I)


def results_files(st, year, cache_dir):
    """The general-election files of a state's openelections-results repo for one election day."""
    if st not in RESULTS_REPOS:
        return []
    path = os.path.join(cache_dir, "oe_trees", f"results_{st.lower()}.json")
    if not os.path.exists(path):
        os.makedirs(os.path.dirname(path), exist_ok=True)
        token = github_token()
        req = urllib.request.Request(
            f"https://api.github.com/repos/openelections/openelections-results-{st.lower()}/git/trees/HEAD?recursive=1",
            headers={"User-Agent": "midterm-map-builder", **({"Authorization": f"Bearer {token}"} if token else {})})
        with urllib.request.urlopen(req, timeout=60) as resp, open(path, "w", encoding="utf-8") as out:
            out.write(resp.read().decode("utf-8"))
    tree = json.load(open(path, encoding="utf-8")).get("tree", [])
    date = OPENELECTIONS_DATES.get(year)
    files = [t["path"] for t in tree if t["type"] == "blob" and date
             and re.search(rf"(^|/){date}__{st.lower()}__general__(county|parish|precinct)__raw\.csv$", t["path"], re.I)]
    return sorted(files, key=lambda p: "precinct" in p)  # county files first


def results_place_fips(sfips, division, row, places):
    """County FIPS of a results-repo row, from its OCD division id, else its (parent) jurisdiction name."""
    for kind, value in re.findall(r"(county|parish|place):([^/]+)", division):
        name = value.replace("_", " ").replace("~", "'")  # OCD ids write "prince_george~s" for Prince George's
        if kind == "place":
            # independent cities (VA, MD's Baltimore city, MO's St. Louis city) and Carson City, NV
            fips = (county_fips_from_name(sfips, f"{name} city", places, similar=False)
                    or county_fips_from_name(sfips, name, places, similar=False))
        else:
            fips = county_fips_from_name(sfips, name, places, similar=False) or county_fips_from_name(sfips, name, places)
        if fips:
            return fips, name
    for col in ("parent_jurisdiction", "jurisdiction"):
        name = (row.get(col) or "").strip()
        if name and not TOTAL_ROW.match(name):
            fips = county_fips_from_name(sfips, name, places, similar=False)
            if fips:
                return fips, name
    return None, (row.get("parent_jurisdiction") or row.get("jurisdiction") or "").strip()


def read_results_repo(st, year, paths, cache_dir, unmatched):
    """Yield the U.S. House rows of openelections-results files in the standard layout."""
    places = load_places(cache_dir)
    sfips = STATE_FIPS[st]
    one_seat = SEATS[year][st] == 1
    for path in paths:
        local = download(f"https://raw.githubusercontent.com/openelections/openelections-results-{st.lower()}/HEAD/{path}",
                         cache_dir, os.path.join("oe_results", st.lower(), os.path.basename(path)))
        with open(local, encoding="utf-8-sig", errors="replace", newline="") as f:
            for r in csv.DictReader(f):
                office = r.get("office") or ""
                if not (HOUSE_OFFICE.search(office) or RESULTS_HOUSE_OFFICE.match(office)) or RESULTS_STATE_OFFICE.search(office):
                    continue
                if is_true(r.get("special")) or (r.get("election_type") or "general").strip().lower() != "general":
                    continue
                candidate = (r.get("name_raw") or f"{r.get('first_name', '')} {r.get('last_name', '')}").strip()
                votes = to_int(r.get("votes"))
                division = r.get("division") or ""
                fips, place = results_place_fips(sfips, division, r, places)
                if not fips:
                    if votes and not NOT_A_VOTE.match(candidate.upper()):
                        unmatched[place or "(blank)"] += votes
                    continue
                district = "00" if one_seat else (re.search(r"\d+", r.get("district") or "") or [""])[0]
                party = simplify_party(r.get("party") or "")
                party = CORRECTIONS.get((year, st, candidate.upper()), party)
                votes_type = (r.get("votes_type") or "").strip().lower()
                yield {"county_fips": fips, "jurisdiction_fips": place, "precinct": division, "district": district,
                       "candidate": candidate, "party_detailed": party, "party_simplified": party,
                       # a blank votes_type is the row's total; per-method rows are added up when there is none
                       "mode": "TOTAL" if votes_type in ("", "total") else votes_type,
                       "votes": votes if votes is not None else ""}


# ---------------------------------------------------------------------------- shared processing

def aggregate(rows, st, year, problems):
    """Standard-layout rows -> {(fips, district): [dem, rep, other]}."""
    # 1. drop rows that are not votes for a candidate
    kept = [r for r in rows if r["party_simplified"] in ("DEMOCRAT", "REPUBLICAN")
            or not NOT_A_VOTE.match(r["candidate"].strip().upper())]
    if SEATS[year][st] == 1:
        for r in kept:
            r["district"] = "00"

    # 1b. some rows have no district (e.g. Washington 2022): take it from the same candidate's other rows
    candidate_district = collections.defaultdict(set)
    for r in kept:
        if str(r["district"]).strip():
            candidate_district[r["candidate"]].add(r["district"])
    for r in kept:
        if not str(r["district"]).strip() and len(candidate_district.get(r["candidate"], ())) == 1:
            r["district"] = next(iter(candidate_district[r["candidate"]]))
    no_district = sum(to_int(r["votes"]) or 0 for r in kept if not str(r["district"]).strip())
    if no_district:
        problems.append(f"{st} {year}: {no_district:,} votes (write-ins and similar) have no district and are left out")
    kept = [r for r in kept if str(r["district"]).strip()]

    # 2. avoid double counting: if a precinct/candidate/party line has a TOTAL row, use only that
    groups = collections.defaultdict(list)
    for r in kept:
        key = (r["county_fips"], r["jurisdiction_fips"], r["precinct"], r["district"], r["candidate"], r["party_detailed"])
        groups[key].append(r)
    rows = []
    for group in groups.values():
        totals = [r for r in group if str(r["mode"]).strip().upper() == "TOTAL"]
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
    return dict(out)


def district_totals(data):
    districts = collections.defaultdict(lambda: [0, 0, 0])
    for (_, district), votes in data.items():
        for i in range(3):
            districts[district][i] += votes[i]
    return districts


# ---------------------------------------------------------------------------- official totals

def load_reference(year, cache_dir):
    """Official totals per district: {(state, district): (dem, rep, unopposed, unlabeled)} or None."""
    path = None
    if year in FEC_YEARS:
        path = fec_reference(year, cache_dir)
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
            name = str(r.get("candidate", "")).strip().upper()
            if name in ("", "NA") or NOT_A_VOTE.match(name) or "SCATTER" in name or "WRITE" in name:
                continue  # blank, void and scattered ballots, not a candidate
            i = 3  # the reference sometimes has no party for a major candidate (e.g. AL-05 2018)
        else:
            i = 2
        district = "00" if SEATS[year][r["state_po"]] == 1 else clean_district(r["district"])
        lines[(r["state_po"], district, r["candidate"])][i] += to_int(r["candidatevotes"]) or 0
        if i in (0, 1):
            words = [w for w in re.findall(r"[A-Z]+", str(r["candidate"]).upper()) if w not in NAME_SUFFIXES]
            if words and len(words[-1]) > 1:
                REFERENCE_NAMES[year][r["state_po"]].append((words[-1], district, ("DEMOCRAT", "REPUBLICAN")[i]))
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


def xlsx_rows(path, sheet_name):
    """Rows of one worksheet of an .xlsx file as lists of cell values (standard library only)."""
    ns = {"m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
          "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships"}
    with zipfile.ZipFile(path) as z:
        shared = []
        if "xl/sharedStrings.xml" in z.namelist():
            for si in ET.fromstring(z.read("xl/sharedStrings.xml")).findall("m:si", ns):
                shared.append("".join(t.text or "" for t in si.iter(f"{{{ns['m']}}}t")))
        book = ET.fromstring(z.read("xl/workbook.xml"))
        rels = {r.get("Id"): r.get("Target") for r in ET.fromstring(z.read("xl/_rels/workbook.xml.rels"))}
        sheet = next(s for s in book.find("m:sheets", ns) if s.get("name") == sheet_name)
        target = rels[sheet.get(f"{{{ns['r']}}}id")].lstrip("/")
        sheet_xml = ET.fromstring(z.read(target if target.startswith("xl/") else "xl/" + target))
    for row in sheet_xml.iter(f"{{{ns['m']}}}row"):
        values = {}
        for c in row.findall("m:c", ns):
            col = 0
            for ch in re.match(r"[A-Z]+", c.get("r")).group(0):
                col = col * 26 + ord(ch) - 64
            v, kind = c.find("m:v", ns), c.get("t")
            if kind == "s" and v is not None:
                values[col - 1] = shared[int(v.text)]
            elif kind == "inlineStr":
                values[col - 1] = "".join(t.text or "" for t in c.iter(f"{{{ns['m']}}}t"))
            elif v is not None:
                values[col - 1] = v.text
        yield [values.get(i) for i in range(max(values) + 1)] if values else []


def fec_party(value):
    """FEC party label -> (party for load_reference, write-in?). 'W(D)' is a write-in; 'D/WF' and 'DFL' are Democrats."""
    p = str(value or "").strip().upper()
    rest = re.sub(r"W\([^)]*\)", "", p).strip("/ ")
    if not rest and p.startswith("W"):
        return "", True
    words = set(re.findall(r"[A-Z]+", rest))
    if words & {"D", "DFL", "DNL"}:
        return "DEMOCRAT", False
    if words & {"R", "GOP"}:
        return "REPUBLICAN", False
    return rest or "OTHER", rest == "W"


def fec_reference(year, cache_dir):
    """The FEC's official House results for a year, saved in the layout of MEDSL's 1976-2018 file."""
    out_path = os.path.join(cache_dir, f"fec-{year}-house.csv")
    if os.path.exists(out_path):
        return out_path
    src = download(FEC_URL.format(year=year), cache_dir, os.path.join("fec", f"federalelections{year}.xlsx"))
    book = zipfile.ZipFile(src)
    names = [s.get("name") for s in ET.fromstring(book.read("xl/workbook.xml")).iter()
             if s.tag.endswith("}sheet")]
    sheet = next(n for n in names if re.search(r"US House Results by State", n, re.I))
    rows = xlsx_rows(src, sheet)
    header = [str(h or "").strip().upper() for h in next(rows)]
    i_state, i_district = header.index("STATE ABBREVIATION"), header.index("DISTRICT")
    i_name, i_label = header.index("CANDIDATE NAME"), header.index("TOTAL VOTES")
    i_party, i_general = header.index("PARTY"), header.index("GENERAL VOTES")
    with open(out_path, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["year", "state_po", "district", "stage", "special", "candidate", "party", "writein", "candidatevotes"])
        for r in rows:
            r = r + [None] * (len(header) - len(r))
            st, district = (r[i_state] or "").strip(), str(r[i_district] or "").strip()
            name = re.sub(r"\s*#\s*$", "", (r[i_name] or "").strip())  # New York: "Delgado, Antonio  #" on a fusion line
            if "," in name:  # "Kennedy, Robert, Jr." -> "Robert, Jr. Kennedy": the surname must come last (REFERENCE_NAMES)
                last, first = name.split(",", 1)
                name = f"{first.strip()} {last.strip()}"
            if st not in STATE_FIPS or not name or r[i_label] or str(r[i_party] or "").strip().endswith(":"):
                continue
            general = str(r[i_general] or "").strip()
            votes = 1 if general.upper() == "UNOPPOSED" else to_int(general)  # 1 vote marks "unopposed", as in MEDSL
            m = re.match(r"\d+", district)
            if votes is None or not m:
                continue
            party, writein = fec_party(r[i_party])
            w.writerow([year, st, int(m.group(0)), "gen", "UNEXPIRED" in district.upper(),
                        name, party, writein or name.upper().startswith("SCATTER"), votes])
    return out_path


NAME_SUFFIXES = {"JR", "SR", "II", "III", "IV"}
REFERENCE_NAMES = collections.defaultdict(lambda: collections.defaultdict(list))  # year -> state -> [(surname, district, party)]


def tidy_openelections_rows(rows, st, year):
    """Fixes for OpenElections files before adding up."""
    # county-total rows next to precinct rows (e.g. Iowa 2014, blank precinct): keep only the precinct rows
    has_precincts = {(r["county_fips"], r["candidate"]) for r in rows if str(r["precinct"]).strip()}
    rows = [r for r in rows if str(r["precinct"]).strip() or (r["county_fips"], r["candidate"]) not in has_precincts]
    # rows without a party (e.g. Nevada 2014 has no party column): take it from the official results,
    # matching the candidate's surname, preferably in the same district
    known = REFERENCE_NAMES.get(year, {}).get(st, [])
    for r in rows:
        if r["party_simplified"] or not known:
            continue
        words = set(re.findall(r"[A-Z]+", r["candidate"].upper()))
        hits = [(d == clean_district(r["district"]), party) for surname, d, party in known if surname in words]
        if hits:
            r["party_simplified"] = r["party_detailed"] = max(hits)[1]
    return rows


def far(mine, theirs):
    return abs(mine - theirs) > max(TOLERANCE_VOTES, TOLERANCE_SHARE * theirs)


def district_matches(ours, official):
    """Does one district agree with the official totals (two-party total if the official file lacks parties)?"""
    dem, rep, _, unlabeled = official
    if unlabeled:
        return not far(ours[0] + ours[1], dem + rep + unlabeled)
    return not far(ours[0], dem) and not far(ours[1], rep)


def match_share(st, districts, reference):
    """Share of the state's official (contested) districts that our numbers match."""
    official = {d: v for (s, d), v in reference.items() if s == st and not v[2]}
    if not official:
        return 0.0
    return sum(d in districts and district_matches(districts[d], v) for d, v in official.items()) / len(official)


def check_against_reference(st, year, districts, reference, problems, strict):
    """Compare our district totals with the official ones and return the districts to drop.

    Always dropped: a major party with no votes in our data where the official count has thousands
    (it would look uncontested). With strict=True (OpenElections, read with a general-purpose parser)
    any district that differs is dropped; otherwise (MEDSL) small differences are kept and reported,
    because the reference file has errors of its own."""
    drop = set()
    official = {d: v for (s, d), v in reference.items() if s == st}
    for district, (dem, rep, unopposed, unlabeled) in sorted(official.items()):
        ours = districts.get(district)
        if ours is None:
            if unopposed:
                problems.append(f"{st}-{district} {year}: unopposed, not on the ballot, so no county results")
            else:
                problems.append(f"{st}-{district} {year}: MISSING from the source file (official D {dem:,}, R {rep:,})")
            continue
        if unopposed:
            continue
        hole = next((label for label, mine, theirs in (("D", ours[0], dem), ("R", ours[1], rep))
                     if not unlabeled and mine == 0 and theirs > TOLERANCE_VOTES), None)
        if hole or (unlabeled and ours[0] + ours[1] == 0):
            problems.append(f"{st}-{district} {year}: DROPPED, no {hole or 'major-party'} votes in the source "
                            "but thousands officially (would look uncontested)")
            drop.add(district)
        elif not district_matches(ours, official[district]):
            detail = (f"D+R {ours[0] + ours[1]:,} vs official {dem + rep + unlabeled:,}" if unlabeled else
                      f"D {ours[0]:,} vs official {dem:,}; R {ours[1]:,} vs official {rep:,}")
            if strict:
                problems.append(f"{st}-{district} {year}: DROPPED, differs from official: {detail}")
                drop.add(district)
            else:
                problems.append(f"{st}-{district} {year}: kept, but differs from official: {detail}")
    for district in list(districts):
        if district not in official:
            problems.append(f"{st}-{district} {year}: DROPPED, district not in the official results")
            drop.add(district)
    return drop


# ---------------------------------------------------------------------------- one state-year

COUNTY_RESULTS_URL = "https://github.com/pmheideman/us-county-election-results/releases/download/v1.0.0/us_county_results_long.csv"
_county_results = {}


def county_results(cache_dir):
    """Load Heideman's candidate-level county/district returns once per build."""
    if cache_dir not in _county_results:
        results = collections.defaultdict(lambda: collections.defaultdict(lambda: [0, 0, 0]))
        path = download(COUNTY_RESULTS_URL, cache_dir)
        with open(path, encoding="utf-8-sig", newline="") as f:
            for row in csv.DictReader(f):
                year = to_int(row['year'])
                if row['office'] != 'house' or year not in (2002, 2006, 2010, 2014, 2018, 2022):
                    continue
                fips, district, votes = clean_fips(row['county_fips']), clean_district(row['district']), to_int(row['votes'])
                if not fips or not district or votes is None or votes < 0:
                    continue
                party = {'DEM': 0, 'REP': 1}.get(row['party_group'], 2)
                results[(year, row['state_po'])][(fips, district)][party] += votes
        _county_results[cache_dir] = results
    return _county_results[cache_dir]


def fill_from_county_results(st, year, data, cache_dir, reference, problems):
    """Replace missing or mismatching whole districts only when the replacement matches official totals."""
    if reference is None or (year, st) in REFERENCE_ERRORS:
        return data, set()
    candidate = county_results(cache_dir).get((year, st), {})
    ours, theirs = district_totals(data), district_totals(candidate)
    official = {d: v for (s, d), v in reference.items() if s == st and not v[2]}
    filled = {d for d, ref in official.items() if d in theirs and district_matches(theirs[d], ref)
              and (d not in ours or not district_matches(ours[d], ref))}
    if filled:
        data = {k: v for k, v in data.items() if k[1] not in filled}
        data.update({k: v for k, v in candidate.items() if k[1] in filled})
        problems.append(f"{st} {year}: districts {', '.join(sorted(filled))} filled from Heideman county results, checked against official totals")
    return data, filled

def load_state_year(st, year, cache_dir, reference, problems):
    """Return (data, source label, file description) for one state and year."""
    if year in MEDSL_FILES:
        rows = list(read_medsl_state(year, st, cache_dir))
        if not rows:
            problems.append(f"{st} {year}: no regular U.S. House rows in the MEDSL file")
            data, _ = fill_from_county_results(st, year, {}, cache_dir, reference, problems)
            return data, "Heideman" if data else "MEDSL", "county results v1.0.0" if data else ""
        return aggregate(rows, st, year, problems), "MEDSL", "precinct file"
    if year not in MEDSL_PARQUET:
        scratch = []
        data, filled = fill_from_county_results(st, year, {}, cache_dir, reference, scratch)
        if data and match_share(st, district_totals(data), reference) >= 0.5:
            problems.extend(scratch)
            return data, "Heideman", "county results v1.0.0"
        try:
            alternative, source, label = load_openelections(st, year, cache_dir, reference, problems)
        except (OSError, ValueError) as e:
            problems.append(f"{st} {year}: OpenElections unavailable ({e})")
            alternative, source, label = {}, "OpenElections", ""
        if alternative:
            return alternative, source, label
        problems.extend(scratch)
        return data, "Heideman", "county results v1.0.0" if data else ""

    # 2026: OpenElections first; MEDSL where OpenElections has nothing, and as a check where both have the state
    oe_problems = []
    data, source, label = load_openelections(st, year, cache_dir, reference, oe_problems)
    medsl_path = medsl_parquet_csv(year, st, cache_dir, problems)
    medsl = {}
    if medsl_path:
        rows = list(read_medsl_state(year, st, cache_dir, medsl_path))
        medsl = aggregate(rows, st, year, problems if not data else []) if rows else {}
    if not data and medsl:
        return medsl, "MEDSL", os.path.basename(medsl_path)
    problems.extend(oe_problems)
    if data and medsl:
        ours, theirs = district_totals(data), district_totals(medsl)
        for d in sorted(set(ours) | set(theirs)):
            a, b = ours.get(d, [0, 0, 0]), theirs.get(d, [0, 0, 0])
            if far(a[0], b[0]) or far(a[1], b[1]):
                problems.append(f"{st}-{d} {year}: OpenElections and MEDSL differ: D {a[0]:,} vs {b[0]:,}; "
                                f"R {a[1]:,} vs {b[1]:,}")
    return data, source, label


def load_openelections(st, year, cache_dir, reference, problems, min_share=0.5):
    """Best OpenElections reading of a state-year: (data, "OpenElections", file description)."""
    files = openelections_files(st, year, cache_dir)
    attempts = [(label, read_openelections, paths) for label, paths in openelections_attempts(files)]
    # then the openelections-results repo: one file at a time, county level first
    extra = results_files(st, year, cache_dir)
    attempts += [(f"results repo: {os.path.basename(p)}", read_results_repo, [p]) for p in extra]
    if len(extra) > 1:  # e.g. North Carolina 2014: Election Day by precinct, other voting methods by county
        attempts.append((f"results repo: {len(extra)} files together", read_results_repo, extra))
    if not attempts:
        problems.append(f"{st} {year}: no OpenElections files")
        return {}, "OpenElections", ""
    best = None
    for label, reader, paths in attempts:
        attempt_problems, unmatched = [], collections.Counter()
        rows = tidy_openelections_rows(list(reader(st, year, paths, cache_dir, unmatched)), st, year)
        data = aggregate(rows, st, year, attempt_problems)
        if not data:
            continue
        total = sum(sum(v) for v in data.values())
        lost = sum(unmatched.values())
        if lost > 0.005 * (total + lost):
            names = ", ".join(f"{n} ({v:,})" for n, v in unmatched.most_common(4))
            attempt_problems.append(f"{st} {year}: {lost:,} votes in places not matched to a county: {names}")
        if reference is not None and (year, st) not in REFERENCE_ERRORS:
            score = match_share(st, district_totals(data), reference)
        else:
            # no official totals: prefer the attempt that places the most votes in counties
            score = total / (total + lost) if total else 0
        if best is None or score > best[0]:
            best = (score, data, label, attempt_problems)
        if score >= 0.95:
            break
    if best is None:
        problems.append(f"{st} {year}: OpenElections files have no U.S. House rows that could be read")
        return {}, "OpenElections", ""
    score, data, label, attempt_problems = best
    if reference is not None and (year, st) not in REFERENCE_ERRORS and score < min_share:
        problems.append(f"{st} {year}: LEFT OUT, best OpenElections file ({label}) matches only {score:.0%} "
                        "of districts' official totals")
        return {}, "OpenElections", label
    problems.extend(attempt_problems)
    return data, "OpenElections", label


def fill_from_openelections(st, year, data, cache_dir, reference, problems):
    """MEDSL years: districts missing from the MEDSL file or far from the official totals (e.g. New York
    2018, Indiana 2022) are taken from OpenElections instead, if OpenElections matches the official totals.
    Returns (data, set of districts filled)."""
    districts = district_totals(data)
    official = {d: v for (s, d), v in reference.items() if s == st and not v[2]}
    bad = sorted(d for d, v in official.items() if d not in districts or not district_matches(districts[d], v))
    if not bad:
        return data, set()
    scratch = []
    try:
        oe_data, _, label = load_openelections(st, year, cache_dir, reference, scratch, min_share=0.0)
    except Exception as e:  # e.g. no repository for the state
        problems.append(f"{st} {year}: could not read OpenElections to fill gaps ({e})")
        return data, set()
    oe_districts = district_totals(oe_data)
    filled = {d for d in bad if d in oe_districts and district_matches(oe_districts[d], official[d])}
    if filled:
        data = {k: v for k, v in data.items() if k[1] not in filled}
        data.update({k: v for k, v in oe_data.items() if k[1] in filled})
        problems.append(f"{st} {year}: district(s) {', '.join(sorted(filled))} taken from OpenElections ({label}), "
                        "because the MEDSL file is missing them or differs from the official totals")
    return data, filled


# ---------------------------------------------------------------------------- main

def build(years, states, cache_dir, out_path, report_path):
    places = load_places(cache_dir)
    county_names, state_names = places["counties"], places["states"]

    problems, report_rows, output, checked = [], [], [], {}
    for year in years:
        reference = load_reference(year, cache_dir)
        checked[year] = reference is not None
        if reference is None:
            problems.append(f"all states {year}: no official district totals available yet, so districts were not "
                            "checked (add the year to FEC_YEARS once the FEC publishes its results)")
        print(f"{year}:" + ("" if reference else " (no official totals to check against)"), flush=True)
        for st in states:
            data, source, label = load_state_year(st, year, cache_dir, reference, problems)
            filled, county_filled = set(), set()
            if source == "MEDSL" and reference is not None and data:
                data, county_filled = fill_from_county_results(st, year, data, cache_dir, reference, problems)
                data, filled = fill_from_openelections(st, year, data, cache_dir, reference, problems)
            districts = district_totals(data)
            if reference is not None and data:
                if (year, st) in REFERENCE_ERRORS:
                    problems.append(f"{st} {year}: not checked, {REFERENCE_ERRORS[(year, st)]}")
                else:
                    drop = check_against_reference(st, year, districts, reference, problems,
                                                   strict=source in ("OpenElections", "Heideman"))
                    data = {k: v for k, v in data.items() if k[1] not in drop}
                    for d in drop:
                        districts.pop(d, None)
            uncontested = sorted(d for d, v in districts.items()
                                 if min(v[0], v[1]) < UNCONTESTED_SHARE * (v[0] + v[1]))
            verified = reference is not None and (year, st) not in REFERENCE_ERRORS  # already checked if so
            for d in uncontested:
                dem, rep, other = districts[d]
                if not verified and other > 0.25 * (dem + rep + other):
                    problems.append(f"{st}-{d} {year}: CHECK, counted as uncontested but other candidates got "
                                    f"{other / (dem + rep + other):.0%}; make sure no major-party candidate is "
                                    "mislabelled (add it to CORRECTIONS if so)")
            missing_fips = sorted({f for f, _ in data if f not in county_names})
            if missing_fips:
                problems.append(f"{st} {year}: county codes not on the map: {', '.join(missing_fips)}")
            seats = SEATS[year][st]
            if data and len(districts) != seats:
                problems.append(f"{st} {year}: {len(districts)} districts found, state has {seats} seats")
            report_rows.append((year, st, source if data else "none", label, len(districts), seats,
                                len(uncontested), len({f for f, _ in data})))
            for (fips, district), (dem, rep, other) in sorted(data.items()):
                output.append([fips, county_names.get(fips, ""), state_names.get(fips[:2], ""), year, district,
                               dem, rep, other, dem + rep + other,
                               "OpenElections" if district in filled else "Heideman" if district in county_filled else source])
            print(f"  {st}: {len(districts)}/{seats} districts, {len(uncontested)} uncontested"
                  + (f" [{source}: {label}]" if data else " [no data]"), flush=True)

    with open(out_path, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["fips", "county", "state", "year", "district", "dem_votes", "rep_votes", "other_votes",
                    "total_votes", "source"])
        w.writerows(output)

    lines = ["# midterms.csv build report", "",
             f"Built by `build_midterms.py` for {', '.join(map(str, years))}: MEDSL precinct returns for 2018 and "
             "2022 (with gaps filled from OpenElections), OpenElections data and results repositories for the "
             "other years, Heideman county results for checked gaps, and MEDSL for 2026 states OpenElections lacks. The `source` column says which, per row.",
             "Checked against official district totals: " +
             ", ".join(f"{y} {'yes' if checked[y] else 'NO'}" for y in years) + ".", "",
             "## Coverage", "",
             "| State | " + " | ".join(map(str, years)) + " |", "|---|" + "---|" * len(years)]
    have = {(y, s): src != "none" for y, s, src, *_ in report_rows}
    lines += [f"| {s} | " + " | ".join("✓" if have.get((y, s)) else "✗" for y in years) + " |" for s in states]
    if places["fuzzy_log"]:
        lines += ["", "## County names matched by similarity", "",
                  "No exact match, so the closest county name was used:", ""]
        lines += [f"- {m}" for m in sorted(set(places["fuzzy_log"]))]
    lines += ["", "## Problems to know about", ""]
    lines += [f"- {p}" for p in problems] or ["- none"]
    lines += ["", "## Per state", "",
              "| Year | State | Source | File | Districts found | Seats | Uncontested districts | Counties |",
              "|---|---|---|---|---|---|---|---|"]
    lines += [f"| {y} | {s} | {src} | {lab} | {d} | {seats} | {u} | {c} |"
              for y, s, src, lab, d, seats, u, c in report_rows]
    open(report_path, "w", encoding="utf-8", newline="\n").write("\n".join(lines) + "\n")

    print(f"\nWrote {out_path} ({len(output):,} rows) and {report_path}.")
    print(f"{len(problems)} problem(s), see {report_path}.")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--years", nargs="*", type=int, default=YEARS, help=f"years ({', '.join(map(str, YEARS))})")
    ap.add_argument("--states", nargs="*", default=STATES, help="state abbreviations")
    ap.add_argument("--cache", default="data_cache", help="folder for downloaded files")
    ap.add_argument("--out", default="midterms.csv")
    ap.add_argument("--report", default="midterms_report.md")
    args = ap.parse_args()
    bad = [y for y in args.years if y not in YEARS]
    if bad:
        sys.exit(f"No source for {bad}; available: {YEARS}")
    build(sorted(args.years), [s.upper() for s in args.states], args.cache, args.out, args.report)
