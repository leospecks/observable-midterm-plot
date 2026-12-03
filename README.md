# U.S. House midterms by county

An interactive county map of U.S. House midterm results, built with D3 and hosted locally. Pick a midterm on the
timeline, a metric (swing since the previous midterm, swing toward the president's party, winner and margin, total
votes, change in turnout) and a style (spikes, bars or filled counties). Click a state to zoom in. Counties where a
House race had no Democrat or no Republican are greyed out.

Data: **2006–2026 midterms** (with 2002 as the comparison year for 2006), summed to counties and checked district
by district against official totals (MEDSL's file to 2014, the FEC's for 2018 and 2022). The sources are Paul
Heideman's county-level results (most of 2002–2014), MIT Election Data + Science Lab precinct returns (2018, 2022)
and OpenElections (2026 and remaining gaps). Coverage is 47–49 states for every year from 2002 to 2022 and 12 so far
for 2026; see `DATA_SOURCES.md`.

## Run it

```powershell
python -m http.server 8000
```

Then open http://localhost:8000. Opening `index.html` straight from disk won't work, because the browser
blocks loading the CSV. The page loads D3 and the county map from a CDN, so it needs an internet connection.

## Files

| File | What it is |
|---|---|
| `index.html` | The figure |
| `midterms.csv` | County × district × year results used by the map |
| `build_midterms.py` | Downloads the source data and builds `midterms.csv`; also writes `midterms_report.md` |
| `midterms_report.md` | Data checks: coverage per state and year, missing districts, differences from official totals, fixes applied |
| `DATA_SOURCES.md` | Where the data comes from, known gaps, and how it was checked |
| `headshots/` | Bush and Obama headshots for the timeline (see `DATA_SOURCES.md`) |

## Rebuild the data

```powershell
python build_midterms.py     # about 2 GB of downloads, cached in data_cache/
```

The script uses only the Python standard library. The one exception is optional: MEDSL publishes its 2026
results as Parquet files, and reading those needs `pip install duckdb` (or pyarrow). Without it, those states are
skipped and the report says so. Log in with the GitHub CLI (`gh auth login`) or set `GITHUB_TOKEN` first: without
a token GitHub's rate limit can cut off OpenElections downloads part-way, and those states drop out of the build.

## Credits

- **County election data:** Paul Heideman, [U.S. county-level election results, 1990–2024, v1.0.0](https://doi.org/10.5281/zenodo.22976553), CC BY 4.0. The release's `SOURCES.csv` lists the underlying state sources and their terms.
- **Election data:** [MIT Election Data + Science Lab](https://electionlab.mit.edu/) (MEDSL), precinct-level
  returns for 2018, 2022 and 2026 and official district totals for checking 2002–2014;
  [OpenElections](https://openelections.net/) for 2026 and districts the other sources lack; the
  [FEC](https://www.fec.gov/)'s official 2018 and 2022 House results for checking; Census Bureau county and town
  name lists.
- **Map:** [us-atlas](https://github.com/topojson/us-atlas) county boundaries.
- **Map design:** adapted from
  [A Better Way to Visualize US Elections 2020 Results](https://observablehq.com/@kushleshkumar/a-better-way-to-visualize-us-elections-2020-results)
  by Kushlesh Kumar (ISC License; the notice is kept in `index.html`).
