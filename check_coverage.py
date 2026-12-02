"""
Check which free sources have U.S. House midterm results at county level (or finer) for each state and year.

Sources checked
  - OpenElections: one GitHub repo per state, openelections/openelections-data-XX
  - MIT Election Data + Science Lab (MEDSL): MEDSL/2018-elections-official, 2022-..., 2026-...

How it works
  1. Ask the GitHub API for the full file list of each repo (one request per repo).
  2. For each state and midterm, pick the general-election files for that election day.
  3. Download those files one at a time, reading row by row, and stop at the first U.S. House row.
     A "house" status means such a row was found in a file with a county (or finer) breakdown.
  4. Write coverage.csv (one row per state and year) and coverage.md (a table).

Only the Python standard library is used. Run it from this folder:
    python check_coverage.py                       # all states, all midterms 2002-2026
    python check_coverage.py --states WI TX --years 2006 2010

A GitHub token avoids the API limit of 60 requests per hour. The script uses the GITHUB_TOKEN
environment variable, or the GitHub CLI's login (`gh auth token`) if that is installed.
"""
import argparse
import csv
import io
import json
import os
import re
import subprocess
import sys
import time
import urllib.error
import urllib.request

MIDTERMS = {2002: "20021105", 2006: "20061107", 2010: "20101102", 2014: "20141104",
            2018: "20181106", 2022: "20221108", 2026: "20261103"}

STATE_FIPS = {
    "AL": "01", "AK": "02", "AZ": "04", "AR": "05", "CA": "06", "CO": "08", "CT": "09", "DE": "10",
    "FL": "12", "GA": "13", "HI": "15", "ID": "16", "IL": "17", "IN": "18", "IA": "19", "KS": "20",
    "KY": "21", "LA": "22", "ME": "23", "MD": "24", "MA": "25", "MI": "26", "MN": "27", "MS": "28",
    "MO": "29", "MT": "30", "NE": "31", "NV": "32", "NH": "33", "NJ": "34", "NM": "35", "NY": "36",
    "NC": "37", "ND": "38", "OH": "39", "OK": "40", "OR": "41", "PA": "42", "RI": "44", "SC": "45",
    "SD": "46", "TN": "47", "TX": "48", "UT": "49", "VT": "50", "VA": "51", "WA": "53", "WV": "54",
    "WI": "55", "WY": "56",
}

# Office names used for the U.S. House across states, e.g. "U.S. House", "U. S. Representative",
# "United States Representative", "Representative in Congress", "US House of Representatives".
HOUSE_OFFICE = re.compile(r"\b(u\.?\s?s\.?|united states)\s*(house|rep)|congress|^\s*representative\s*$", re.I)
STATE_OFFICE = re.compile(r"state (house|rep|senate)|delegates|assembly|legislat", re.I)
# Column names that show results are broken down by county or something finer
LOCAL_COLUMNS = {"county", "parish", "town", "ward", "precinct", "jurisdiction", "municipality",
                 "election_district", "state_legislative_district", "county_code"}
LEVEL_WORDS = {"county", "precinct", "town", "ward", "municipality", "parish", "state"}
HOUSE_FILE = re.compile(r"(us_house|u_s_house|congress|us_rep|united_states_rep|__house(__|\.))", re.I)
OTHER_OFFICE_FILE = re.compile(r"governor|senate|attorney|secretary|treasurer|auditor|controller|comptroller|"
                               r"commissioner|delegates|state_house|assembly|judge|justice|superintendent|"
                               r"board|proposition|amendment|lieutenant|insurance|equalization", re.I)


# ---------------------------------------------------------------------------- GitHub helpers

def github_token():
    if os.environ.get("GITHUB_TOKEN"):
        return os.environ["GITHUB_TOKEN"]
    try:
        out = subprocess.run(["gh", "auth", "token"], capture_output=True, text=True, timeout=20)
        return out.stdout.strip() or None
    except (OSError, subprocess.SubprocessError):
        return None


def repo_files(owner, repo, token, cache_dir):
    """All file paths in a GitHub repo (cached on disk so reruns are quick)."""
    cache = os.path.join(cache_dir, f"{owner}__{repo}.json")
    if os.path.exists(cache):
        return json.load(open(cache, encoding="utf-8"))
    req = urllib.request.Request(f"https://api.github.com/repos/{owner}/{repo}/git/trees/HEAD?recursive=1",
                                 headers={"User-Agent": "midterm-coverage-check",
                                          **({"Authorization": f"Bearer {token}"} if token else {})})
    try:
        tree = json.load(urllib.request.urlopen(req, timeout=60))
    except urllib.error.HTTPError as e:
        if e.code == 404:
            return []
        raise
    if tree.get("truncated"):
        print(f"  warning: file list of {repo} is truncated", file=sys.stderr)
    paths = [t["path"] for t in tree["tree"] if t["type"] == "blob"]
    json.dump(paths, open(cache, "w", encoding="utf-8"))
    return paths


def county_counts():
    """Number of counties per state FIPS code, from the same map the figure uses."""
    url = "https://cdn.jsdelivr.net/npm/us-atlas@3/counties-albers-10m.json"
    topo = json.load(urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "midterm-coverage-check"}), timeout=60))
    counts = {}
    for g in topo["objects"]["counties"]["geometries"]:
        counts[g["id"][:2]] = counts.get(g["id"][:2], 0) + 1
    return counts


# ---------------------------------------------------------------------------- file checks

def scan_for_house(owner, repo, path, max_mb):
    """Read a CSV from GitHub row by row until a U.S. House row turns up.
    Returns (office name or None, list of column names, rows read)."""
    url = f"https://raw.githubusercontent.com/{owner}/{repo}/HEAD/{path}"
    resp = urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "midterm-coverage-check"}), timeout=120)
    try:
        text = io.TextIOWrapper(resp, encoding="utf-8", errors="replace", newline="")
        reader = csv.reader(text)
        header = [h.strip().lower() for h in next(reader, [])]
        office_col = next((header.index(c) for c in ("office", "officename", "office_name", "race") if c in header), None)
        rows, limit = 0, (max_mb * 1_000_000 / 60 if max_mb else None)  # rough rows-per-MB guess
        for row in reader:
            rows += 1
            if office_col is not None and len(row) > office_col:
                office = row[office_col]
                if HOUSE_OFFICE.search(office) and not STATE_OFFICE.search(office):
                    return office, header, rows
            if limit and rows > limit:
                break
        return None, header, rows
    finally:
        resp.close()


def classify_file(name, state):
    """Sort a general-election file into: house-specific, statewide, per-county, other-office."""
    stem = name.lower().rsplit(".", 1)[0]
    extra = stem.split("__")[3:]  # parts after date__state__general
    if HOUSE_FILE.search(name) and not OTHER_OFFICE_FILE.search(name):
        return "house_file"
    if all(p.replace("-level", "").replace("_level", "") in LEVEL_WORDS for p in extra):  # e.g. "county-level"
        return "statewide"
    if OTHER_OFFICE_FILE.search(name):
        return "other_office"
    return "per_county"


def check_openelections(state, year, paths, n_counties, max_mb):
    date = MIDTERMS[year]
    st = state.lower()
    files = [p for p in paths
             if re.search(rf"(^|/){date}__{st}__general", p, re.I) and p.lower().endswith(".csv")]
    result = {"state": state, "year": year, "source": "OpenElections", "status": "none", "office": "",
              "local_columns": "", "file": "", "files": len(files), "note": ""}
    if not files:
        return result
    groups = {"house_file": [], "statewide": [], "per_county": [], "other_office": []}
    for p in files:
        groups[classify_file(os.path.basename(p), st)].append(p)

    # house-specific and statewide files first; one per-county file is enough to see the format
    order = groups["house_file"] + groups["statewide"] + groups["per_county"][:1]
    statewide_only = None
    for p in order:
        try:
            office, header, rows = scan_for_house("openelections", f"openelections-data-{st}", p, max_mb)
        except Exception as e:  # network trouble or an unreadable file: note it and keep going
            result["note"] += f"could not read {os.path.basename(p)} ({e}); "
            continue
        if not office:
            continue
        local = sorted(LOCAL_COLUMNS & set(header))
        if not local and p in groups["per_county"]:
            local = ["county (from file name)"]  # e.g. 20021105__nv__general__clark.csv
        if not local:
            # e.g. Texas has a statewide-totals file next to a by-county file: keep looking
            statewide_only = statewide_only or (office, p)
            continue
        result.update(office=office, local_columns=" ".join(local), file=p)
        if p in groups["per_county"]:
            n = len(groups["per_county"])
            result["note"] += f"only per-county files: {n} of {n_counties} counties; "
            result["status"] = "house" if n >= 0.9 * n_counties else "partial"
        else:
            result["status"] = "house"
        return result
    if statewide_only:
        result.update(status="statewide-only", office=statewide_only[0], file=statewide_only[1])
        result["note"] += "House rows found but no county/precinct column; "
        return result
    result["status"] = "no-house"
    result["note"] += f"checked {len(order)} file(s), no U.S. House rows"
    return result


def check_medsl(state, year, medsl_files):
    """MEDSL publishes precinct files with every office; this only checks that the state's file exists."""
    paths = medsl_files.get(year, [])
    st = state.lower()
    if year == 2018 and "HOUSE/HOUSE_precinct_general.zip" in paths:
        hit = "HOUSE/HOUSE_precinct_general.zip"
    else:
        hit = next((p for p in paths if re.search(rf"individual_states/({year}-{st}-|{st}{str(year)[2:]}\.)", p)), None)
    return {"state": state, "year": year, "source": "MEDSL", "status": "house" if hit else "none",
            "office": "", "local_columns": "precinct", "file": hit or "", "files": 1 if hit else 0,
            "note": "precinct file present (not opened)" if hit else ""}


# ---------------------------------------------------------------------------- main

def check_coverage(states, years, cache_dir="coverage_cache", max_mb=None):
    """Return one dict per state and year, using MEDSL where it has the state and OpenElections otherwise."""
    os.makedirs(cache_dir, exist_ok=True)
    token = github_token()
    if not token:
        print("No GitHub token found; the API allows 60 requests per hour without one.", file=sys.stderr)
    counts = county_counts()
    medsl = {y: repo_files("MEDSL", f"{y}-elections-official", token, cache_dir) for y in years if y >= 2018}
    rows = []
    for state in states:
        paths = repo_files("openelections", f"openelections-data-{state.lower()}", token, cache_dir)
        for year in years:
            t0 = time.time()
            row = check_medsl(state, year, medsl) if year >= 2018 else None
            if row is None or row["status"] != "house":
                oe = check_openelections(state, year, paths, counts.get(STATE_FIPS[state], 0), max_mb)
                if row is None or oe["status"] != "none":
                    row = oe
            rows.append(row)
            print(f"{state} {year}: {row['status']:<14} {row['source']:<13} {row['office'][:35]:<35} "
                  f"({time.time() - t0:.0f}s) {row['note']}", flush=True)
    return rows


def write_outputs(rows, years, csv_path="coverage.csv", md_path="coverage.md"):
    with open(csv_path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)
    symbol = {"house": "✓", "partial": "◐", "statewide-only": "T", "no-house": "✗", "none": "✗"}
    by = {(r["state"], r["year"]): r for r in rows}
    states = sorted({r["state"] for r in rows})
    lines = ["| State | " + " | ".join(map(str, years)) + " |", "|---|" + "---|" * len(years)]
    lines += [f"| {s} | " + " | ".join(symbol[by[(s, y)]["status"]] for y in years) + " |" for s in states]
    lines += ["", "✓ House results by county or finer · ◐ only some counties · T statewide totals only · ✗ not found"]
    open(md_path, "w", encoding="utf-8", newline="\n").write("\n".join(lines) + "\n")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--states", nargs="*", default=sorted(STATE_FIPS), help="state abbreviations, e.g. WI TX")
    ap.add_argument("--years", nargs="*", type=int, default=list(MIDTERMS), help="midterm years")
    ap.add_argument("--max-mb", type=float, default=None,
                    help="stop reading a file after roughly this many MB (faster, but may miss House rows)")
    ap.add_argument("--cache", default="coverage_cache", help="folder for cached repo file lists")
    args = ap.parse_args()
    states = [s.upper() for s in args.states]
    rows = check_coverage(states, args.years, args.cache, args.max_mb)
    write_outputs(rows, args.years)
    print(f"\nWrote coverage.csv and coverage.md ({len(rows)} state-years).")
