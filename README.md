# U.S. House midterms by county

An interactive county map of U.S. House midterm results, built with D3 and written as Observable notebook
cells. Pick a midterm on the timeline, a metric (swing since the previous midterm, swing toward the
president's party, winner and margin, total votes, change in turnout) and a style (spikes, bars or filled
counties). Click a state to zoom in. Counties where a House race had no Democrat or no Republican are
greyed out.

Data so far: **2018 and 2022**, from MIT Election Data + Science Lab precinct returns summed to counties.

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

## Rebuild the data

```powershell
python build_midterms.py     # about 150 MB of downloads, cached in data_cache/
python check_coverage.py     # optional: refresh the coverage table
```

Both scripts use only the Python standard library.

## Credits

- **Election data:** [MIT Election Data + Science Lab](https://electionlab.mit.edu/) (MEDSL), precinct-level
  returns for 2018 and 2022. Coverage checks also use [OpenElections](https://openelections.net/).
- **Map:** [us-atlas](https://github.com/topojson/us-atlas) county boundaries.
- **Map design:** adapted from
  [A Better Way to Visualize US Elections 2020 Results](https://observablehq.com/@kushleshkumar/a-better-way-to-visualize-us-elections-2020-results)
  by Kushlesh Kumar (ISC License).

Code is under the ISC License (see `LICENSE`).
