# Data sources: U.S. House midterm results by county (free sources only)

## Where each year comes from

| Year | Main source | Also used | States in `midterms.csv` |
|---|---|---|---|
| 2002 (comparison year for 2006) | Heideman county results | OpenElections | 47 |
| 2006 | Heideman county results | OpenElections | 48 |
| 2010 | Heideman county results | OpenElections | 48 |
| 2014 | Heideman county results | OpenElections | 48 |
| 2018 | MEDSL precinct returns | Heideman, OpenElections for districts MEDSL lacks or gets wrong | 49 |
| 2022 | MEDSL precinct returns | Heideman, OpenElections for districts MEDSL lacks or gets wrong | 49 |
| 2026 | OpenElections | MEDSL for DE and VT (OK and WY as a cross-check) | 12 so far |

The `source` column of `midterms.csv` says which source each row came from. The state-by-state coverage table is
at the top of `midterms_report.md`.

- **Heideman county results:** Paul Heideman, *U.S. county-level election results: President, U.S. House and U.S.
  Senate, 1990–2024*, v1.0.0, [Zenodo](https://doi.org/10.5281/zenodo.22976553)
  ([source and documentation](https://github.com/pmheideman/us-county-election-results)), CC BY 4.0. The release's
  `SOURCES.csv` identifies the upstream state records and their terms. The build downloads the candidate-level file
  and adds it up by county and district. For 2002–2014 it uses this source for a state when at least half the
  state's districts match the official totals, and otherwise tries OpenElections. For 2018 and 2022 it fills MEDSL
  districts that are missing or don't match, before trying OpenElections. Rows with a blank district are skipped.
  It covers the contiguous 48 states through 2024, so it doesn't help with Alaska, Hawaii or 2026.
- **MEDSL** ([MIT Election Data + Science Lab](https://github.com/MEDSL)): `2018-elections-official` and
  `2022-elections-official` (one zip per state, precinct level, added up to counties) and `2026-elections-official`
  (Parquet files; reading them needs `pip install duckdb` or pyarrow).
- **OpenElections** ([github.com/openelections](https://github.com/openelections)): the `openelections-data-XX`
  repos (county, precinct or town files, one repo per state) and the older, standardised `openelections-results-XX`
  repos. 2026 results are still being certified and collected; check again in early-to-mid 2027.

### Swing needs two consecutive midterms

| Midterm | Compared with | States with both years in `midterms.csv` |
|---|---|---|
| 2006 | 2002 | 47 |
| 2010 | 2006 | 48 |
| 2014 | 2010 | 47 |
| 2018 | 2014 | 48 |
| 2022 | 2018 | 49 |
| 2026 | 2022 | 12 so far |

## Building midterms.csv

```powershell
python build_midterms.py          # all years; downloads are cached in data_cache/
python build_midterms.py --years 2014 --states TX   # just some, for testing
```

**Refreshing 2026:** repository file lists and converted files are cached for good, so new or updated 2026
results won't appear until you delete `data_cache/oe_trees/` (OpenElections and MEDSL file lists) and
`data_cache/medsl2026/` (MEDSL's converted Parquet files). Run `pip install duckdb` first, or new MEDSL states
are skipped (the report says so).

It writes `midterms.csv` and a check report, `midterms_report.md`. The report has a coverage table, every
problem found, and which file was used for each state and year. The steps, and every fix for problems in the
sources, are described at the top of `build_midterms.py`.

Use a GitHub token (the `GITHUB_TOKEN` environment variable, or a GitHub CLI login): without one, GitHub's limit of
60 API requests per hour can cut off OpenElections file lists part-way, and those states drop out of the build.

**OpenElections files:** each state's files differ, so the script tries them in turn (county summary first, then
precinct files, then one-file-per-county sets, then the `openelections-results-XX` files) and keeps the one that
matches the official district totals. Names are turned into county codes with Census name lists (results-repo rows
carry an OCD id such as `.../state:va/place:alexandria`, so independent cities stay apart from the counties of the
same name). Towns are used for New England, and a very similar name is accepted for typos; those matches are
listed in the report.

**How the numbers are checked** (all reference files are downloaded automatically)
- **2002–2014:** every district is compared with MEDSL's official district totals (`1976-2018-house.csv`).
  - **Heideman and OpenElections districts** that differ are left out.
  - **States** where under half the districts match are left out entirely.
- **2018 and 2022:** compared with the FEC's official results (`federalelections2018.xlsx`, `federalelections2022.xlsx`),
  read with the standard library. The FEC is used for 2018 too, because MEDSL's file doubles every California
  count and is too low for Maryland.
  - **MEDSL districts** that differ are kept and listed. Where Heideman or OpenElections has the district and
    matches, its numbers are used instead (the `source` column says which).
  - Two districts differ because the files disagree on a party, not on the votes: in CA-02 2022 MEDSL lists Douglas
    Brower as a Republican and the FEC as a Democrat, and WI-04 2018 seems to have the Republican's and the
    independent's votes swapped in the FEC file.
- **2026** has no official reference yet. Only the seat counts and possible party mislabels are checked; for OK and
  WY, OpenElections and MEDSL are compared with each other (they agree).

**Fixes to the MEDSL files**
- Subtotal rows listed as precincts ("Camden Totals", "District 1 Totals", "COUNTY TOTAL", "TOTAL") are removed;
  they tripled New Jersey 2022, doubled Idaho 2022 and inflated OR-05 2018, MS-02 2022 and MI-01 2022.
- Write-in candidates count as "other" even when the file gives them a party (WI-08 2022 had a 1.4% Democratic
  write-in that made the uncontested seat look contested).

**Main gaps**

| Year | States missing from `midterms.csv` |
|---|---|
| 2002 | AK HI WY |
| 2006, 2010 | AK HI |
| 2014 | AK CT |
| 2018, 2022 | AK |
| 2026 | all but AL AZ DE KY MI MN MS OK SC SD VT WY |

- **Alaska** has no county-level results in any source: it reports by state House district, not borough.
- **Hawaii 2002–2010:** Heideman doesn't cover Hawaii, OpenElections has no 2002 or 2006 files, and its 2010 file
  doesn't match the official totals.
- **Wyoming 2002:** the OpenElections file lacks the Democrat in most counties, and Heideman doesn't match.
- **Connecticut 2014:** neither source matches the official totals.
- **Missing districts inside states that are present:** some districts are in neither source, mostly races where
  an unopposed candidate wasn't on the ballot (Florida) or districts left out of the source files (for example
  Alabama 2014 has 3 of 7 districts). Every one is listed in `midterms_report.md`.
- **2026:** 12 states so far, and Michigan has 64 of 83 counties.

## Timeline seat changes

The number under each year on the timeline is the change in the president's party's House seats. It is worked out
from the Clerk of the House's
[party divisions](https://history.house.gov/Institution/Party-Divisions/Party-Divisions/), which are "as of the
initial election results" for each Congress, so later deaths, resignations, special elections and party switches
are not counted. Because of that, some figures differ by one or two from the ones often quoted (2010 is −64 here, not
−63; 2018 is −42, since North Carolina's 9th district was uncertified when the 116th Congress opened).

| Midterm | President's party | Before (Congress) | After (Congress) | Change |
|---|---|---|---|---|
| 2006 | R | 232 (109th) | 202 (110th) | −30 |
| 2010 | D | 257 (111th) | 193 (112th) | −64 |
| 2014 | D | 201 (113th) | 188 (114th) | −13 |
| 2018 | R | 241 (115th) | 199 (116th) | −42 |
| 2022 | D | 222 (117th) | 213 (118th) | −9 |
| 2026 | R | 218 (House before the election) | 173 (AP, 2 Dec 2026) | −45 |

**2026 is provisional and counted differently.** The Clerk has no 120th Congress yet, so 2026 uses the −45 that news
outlets reported (for example Fox News), measured against the House just before the election (218 Republicans), not
the 220 at the start of the 119th Congress. It rests on the AP count of 2 Dec 2026: Republicans 173 seats, with
Minnesota's 1st district in a recount and Louisiana's 5th and 6th in 12 December runoffs. Update the `seats` value
for 2026 in the `presidents` cell of `index.html` once these races are settled.

## Timeline headshots

- **Trump and Biden:** CNN's 2020 election headshots (`politics-static.cnn.io/2020/static-assets/images/headshots/`),
  loaded from CNN, the same images the forked notebook used. CNN's set has no Obama or Bush.
- **Bush and Obama (`headshots/bush.png`, `headshots/obama.png`):** official portraits from Wikimedia Commons
  (`George-W-Bush.jpeg`, `President_Barack_Obama.jpg`; U.S. government works, public domain), with the background
  removed by `rembg` and cropped to 150×150 to match the framing of the CNN images.
