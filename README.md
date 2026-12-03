# U.S. House midterms by county

An interactive county map of U.S. House midterm results, built with D3 and written as Observable notebook
cells. Pick a midterm on the timeline, a metric (swing since the previous midterm, swing toward the
president's party, winner and margin, total votes, change in turnout) and a style (spikes, bars or filled
counties). Click a state to zoom in. Counties where a House race had no Democrat or no Republican are
greyed out.

Data: **2006–2026 midterms** (with 2002 as the comparison year for 2006), summed to counties from MIT Election
Data + Science Lab precinct returns (2018, 2022, and 2026 where OpenElections has nothing yet) and OpenElections
(other years, plus a few 2018 and 2022 districts MEDSL lacks). Every district is checked against official totals
(MEDSL's file to 2014, the FEC's for 2018 and 2022). Coverage varies by year, from 25 states in 2002 and 44 in 2014
to 49 in 2018 and 2022 and 12 so far for 2026; see `DATA_SOURCES.md`.

## Run it locally

```powershell
python -m http.server 8000
```

Then open http://localhost:8000. Opening `index.html` straight from disk won't work, because the browser
blocks loading the CSV.

## Move it to Observable

`cells.md` lists every notebook cell in order, ready to paste into a notebook on observablehq.com.
Attach `midterms.csv` to the notebook first.

## Files

| File | What it is |
|---|---|
| `index.html` | The figure: the notebook cells plus a small loader that runs them locally |
| `cells.md` | The same cells, formatted for pasting into Observable |
| `midterms.csv` | County x district x year results used by the map |
| `build_midterms.py` | Downloads the source data and builds `midterms.csv`; also writes `midterms_report.md` |
| `midterms_report.md` | Data checks: missing districts, differences from official totals, fixes applied |
| `check_coverage.py` | Checks which free sources have county-level House results for each state and year |
| `coverage.csv`, `coverage.md` | Output of `check_coverage.py` |
| `DATA_SOURCES.md` | Where the data comes from, known gaps, and how it was checked |
| `headshots/` | Bush and Obama headshots for the timeline (see `DATA_SOURCES.md`) |

## Rebuild the data

```powershell
python build_midterms.py     # several hundred MB of downloads, cached in data_cache/
python check_coverage.py     # optional: refresh the coverage table
```

Both scripts use only the Python standard library. The one exception is optional: MEDSL publishes its 2026
results as Parquet files, and reading those needs `pip install duckdb` (or pyarrow). Without it, those states are
skipped and the report says so.

## Credits

- **County election data:** Paul Heideman, [U.S. county-level election results, 1990–2024, v1.0.0](https://doi.org/10.5281/zenodo.22976553), CC BY 4.0. The release's `SOURCES.csv` lists the underlying state sources and their terms.
- **Election data:** [MIT Election Data + Science Lab](https://electionlab.mit.edu/) (MEDSL), precinct-level
  returns for 2018, 2022 and 2026 and official district totals for checking 2002–2014;
  [OpenElections](https://openelections.net/) for 2002–2014 and 2026; the [FEC](https://www.fec.gov/)'s official
  2018 and 2022 House results for checking; Census Bureau county and town name lists.
- **Map:** [us-atlas](https://github.com/topojson/us-atlas) county boundaries.
- **Map design:** adapted from
  [A Better Way to Visualize US Elections 2020 Results](https://observablehq.com/@kushleshkumar/a-better-way-to-visualize-us-elections-2020-results)
  by Kushlesh Kumar (ISC License).

Code is under the ISC License (see `LICENSE`).
