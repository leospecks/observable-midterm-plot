# Data acquisition roadmap

Written 2026-12-02. This is the plan for the gaps that are still in `midterms.csv` after the latest build. The
reason for each gap (what is wrong with the files, or what is missing) is in the **Main gaps** section of
[DATA_SOURCES.md](DATA_SOURCES.md). The state-by-state coverage table is at the top of
[midterms_report.md](midterms_report.md).

## Where we stand

| Midterm | States in `midterms.csv` | Swing pairs (this year and the one before) | Most possible* |
|---|---|---|---|
| 2002 | 25 | – | – |
| 2006 | 27 | 23 | 49 |
| 2010 | 32 | 25 | 49 |
| 2014 | 44 | 31 | 49 |
| 2018 | 49 | 44 | 49 |
| 2022 | 49 | 49 | 49 |
| 2026 | 12 | 12 | 49 |
| **Total** | | **184** | **294** |

\* Most possible means all states except Alaska (see decision D1).

The map's main measure is swing, so this roadmap counts progress in **swing pairs**: a state that has two
consecutive midterms. A missing state-year can add 0, 1 or 2 pairs, depending on whether the years on either
side of it are already there.

**How the order was set.** Each gap is ranked by the pairs it would add today, and the ranking is redone after
each addition. A gap that adds 0 now can be worth 1 later. For example, IL 2002 adds nothing until IL 2006 is
filled. So the zero-pair items further down are not unimportant: they simply depend on something else first.

Each item below gives:
- **Pairs:** how many swing pairs it adds today.
- **Kind of work:**
  - *wait*: someone else has to publish the data first.
  - *fix*: a parser change, using a file that is already in `data_cache/`.
  - *new source*: a new download.
  - *decision*: a choice that is yours to make.
- **Source status:**
  - **verified**: the source has been seen and holds the data.
  - **lead**: a source that probably has the data, still unconfirmed.
  - **site exists**: the site was found, but whether it has these exact results is not yet confirmed.

**How data gets checked.** Every new source goes through the same check as now:
- **2002–2014:** compared with MEDSL's official district totals (`1976-2018-house.csv`).
- **2018 and 2022:** compared with the FEC's official results.
- **2026:** no official totals yet (see 1.2).

A district that doesn't match is left out. Nothing goes into `midterms.csv` without passing this check.

---

## Phase 0: Tools that make the rest cheaper (do these first)

Many of the remaining gaps can only be filled from state election offices, which publish Excel files, CSV exports
or PDFs rather than GitHub repositories. Right now each such source would need new code in `build_midterms.py`.
Two small additions would change that.

**0.1 A folder for files downloaded by hand.**
- **What it is:** a `data_manual/` folder holding files such as `{ST}-{year}.csv`. Each file has one row per county (or town), district, party and candidate, with its vote count.
- **How the build uses it:** `build_midterms.py` treats each file as one more attempt in the existing loop, so it goes through the same official-totals check.
- **Why it matters:** this turns every state-archive item below into "download, reshape, drop in the folder" with no code. It also lets a PDF typed in by hand get checked automatically.
- Kind of work: *fix* (about 40 lines).

**0.2 A reader for ElectionStats sites.**
- **What they are:** several states run their official results archives on the same platform, ElectionStats. They publish town- or locality-level results for each contest, and those archives go back decades.
- **Why one reader is enough:** one adapter covers all of them.
- **Sites found:**
  - Vermont: [electionarchive.vermont.gov](https://electionarchive.vermont.gov/about/). Each contest has a "Results CSV" download; **verified**.
  - Connecticut: [electionhistory.ct.gov](https://electionhistory.ct.gov/). **site exists**.
  - New Hampshire: [nh.electionstats.com](https://nh.electionstats.com/), run with NH Public Radio. **site exists**.
  - Virginia: [historical.elections.virginia.gov](https://historical.elections.virginia.gov/). **site exists**; the download format is not confirmed.
- **Reusing the build:** town-to-county mapping already exists for New England. Virginia's independent cities can be matched by name, the same way the results-repo reader does it.
- **What it fills:** see Phase 3. It adds up to about 11 pairs, and it is the largest single lever for the older years.
- Kind of work: *new source*.

**0.3 Make the gap ranking a build option.**
- **What it is:** `python build_midterms.py --gaps` would print the ranked list in this document from `midterms.csv`.
- **Why:** the list in this document then stays current as items are filled.
- Kind of work: *fix*.

---

## Phase 1: Time-bound work (2026 and the 2022 baseline)

### 1.1 2026 refresh, the largest block: about 37 pairs

Each of the 37 states that have 2022 data but no 2026 data adds one pair once its 2026 results come out. Michigan
is in but partial: 64 of 83 counties.

| When | What to do |
|---|---|
| **Monthly from January 2027 until mid-2027** | Delete `data_cache/oe_trees/` and `data_cache/medsl2026/`, then run `pip install duckdb` (once) and `python build_midterms.py --years 2026`. Read the 2026 section of `midterms_report.md`. |
| Each refresh | For states that both OpenElections and MEDSL have, compare the two, as is done now for OK and WY. Look at Michigan's county count. |
| If a state is still missing by around April 2027 | Treat it like a state-archive item: get the state's certified county canvass and drop it into `data_manual/` (0.1). |

- Kind of work: *wait*, then a few minutes per refresh.
- Source: OpenElections and MEDSL `2026-elections-official`. Both are **verified** and already in use.

### 1.2 Official 2026 check

The FEC publishes `federalelections{year}.xlsx` roughly a year or more after the election. Once
`https://www.fec.gov/resources/cms-content/documents/federalelections2026.xlsx` exists, add 2026 to `FEC_YEARS` in
`build_midterms.py`. Until then, 2026 is only checked by comparing the two sources with each other.

- **Before then:** the Clerk of the House's "Statistics of the Congressional Election" is published sooner, as a PDF of district totals. It could serve as a manual check.
- Kind of work: *wait*, then a one-line change.
- Source status: **verified** (the same FEC series as 2018 and 2022).

### 1.3 Indiana 2022: protects 2 pairs

MEDSL's Indiana 2022 file has under half the votes in 8 districts and no IN-07 at all, and OpenElections has no
Indiana 2022 files. The state is still counted as present, which distorts both the 2018→2022 swing and the coming
2022→2026 swing.

- **Lead:** the Indiana Election Division's "Election Results November 8, 2022" page. It is cited by Wikipedia; whether it has a county download is not confirmed.
- **Fallback:** counties publish their own official summary PDFs. Examples found: [Cass](https://www.in.gov/counties/cass/files/Cumulative-Results-OFFICIAL_1.pdf), [Clay](https://www.in.gov/counties/clay/files/Election_Summary_Report_Gen_2022.pdf). With 92 counties, this only makes sense with 0.1.
- **Check:** against the FEC 2022 results. IN-07's official totals are D 117,309 and R 53,631.
- Kind of work: *new source*.

---

## Phase 2: Missing state-years worth 2 pairs each

Each of these sits between two years that are already in `midterms.csv`.

| Gap | Why it is missing now | Where to look | Status | Kind of work |
|---|---|---|---|---|
| **CT 2014** | OpenElections has files for only some towns | Connecticut's ElectionStats site (0.2) | site exists | new source (0.2) |
| **NY 2010** | OpenElections covers 1–2 counties | NY State Board of Elections certified results, which list counties within each district | lead | new source (0.1, typed from PDF) |
| **NC 2010** | Results-repo file has no House rows | NC State Board of Elections [historical results](https://www.ncsbe.gov/results-data/election-results/historical-election-results-data). The download pattern `dl.ncsbe.gov/ENRS/2010_11_02/results_pct_20101102.zip` is guessed from newer years | lead | new source |
| **AR 2006** | No OpenElections files | Arkansas Secretary of State election results archive | lead | new source (0.1) |
| **NM 2006** | No OpenElections files | New Mexico Secretary of State canvass archive | lead | new source (0.1) |

Together these add **10 pairs**.

---

## Phase 3: Remaining missing state-years

### 3a. Fix files we already have (cheapest; no new downloads)

| Gap | What's wrong (details in DATA_SOURCES.md) | Fix | Pairs |
|---|---|---|---|
| WY 2006 | Results-repo file has its columns shifted | Re-map the columns for this file | 1 |
| AL 2014 | Votes listed under the wrong districts | Re-assign each county to its district using the 2012 district map (counties split between districts need care); MEDSL district totals show whether it worked | 1 |
| HI 2010 | 171,611 votes have no county | In Hawaii, precinct numbers begin with the state House district, and each district is in one county, so the county can be worked out | 1 |
| UT 2014 | Only 25 of 29 counties have files | The 4 missing counties from the Lt. Governor's canvass, through 0.1 | 1 |
| IN 2010 | Whole counties at zero | Fill those counties from the Indiana canvass, through 0.1 | 1 |
| OR 2002 | Only 22 of 36 counties have files | The missing counties from the Oregon SOS abstract, through 0.1 | 1 |
| RI 2010 | The "2010" file holds 2012 results | Get the real 2010 file from the RI Board of Elections; tell OpenElections about the mislabelled file | 1 |

### 3b. New sources, ranked by pairs added today

**ElectionStats (once 0.2 exists):**
- **VA:** 2010 adds 1 pair. 2006 and 2002 then each add 1 more (the 2006 and 2010 files in the results repo have no district or candidate names).
- **VT:** 2010 adds 1, then 2006 and 2002.
- **NH:** 2010 adds 1, then 2006 and 2002.
- **CT:** 2014 (already in Phase 2).
- **Total:** up to 11 pairs.

**State election offices, through 0.1.** Every state below is a **lead**. To find each one, search the
state's Secretary of State or elections board site for "official canvass" or "statement of votes" for that year,
broken down by county, for U.S. Representative.

| Pairs today | State-years |
|---|---|
| 1 | IL 2006 · KY 2006 · NE 2006 · OK 2006 · KS 2010 · MN 2010 · NJ 2010 · SC 2010 · SD 2010 · ME 2014 · LA 2014 · MS 2002 · NY 2002 · NC 2002 |
| 0 now, 1 later | IL/KY/NE/OK/KS/MN/NJ/SC/SD 2002 and the 2006 years of the same states · ME, LA, UT, AL, HI, IN 2002–2010 |

Notes on particular states:
- **Maine** reports results by town and uses ranked-choice voting from 2018 onward. ME-02 2018 needs the first-round counts, the same as the other years.
- **Louisiana** holds its main vote in November, with a December runoff when needed. The November vote is the one to use, the same rule as the 2018 and 2022 data.
- **Minnesota** has an Election Results archive with downloadable files for older years. **lead**.

### 3c. A possible shortcut for 2002–2010: the Harvard Election Data Archive

Ansolabehere, Rodden and others collected precinct-level results for 2002–2010 (some sources say 2002–2012) for
most states. A [2022 Scientific Data paper](https://link.springer.com/10.1038/s41597-022-01745-0) and
[Rodden's project page](https://web.stanford.edu/~jrodden/jrhome_files/electiondata.htm) describe it. If it
covers the House race, it could fill most of 3b at once.

It is on Harvard Dataverse, which may ask for a guestbook form with personal details. That is decision D2.
- Status: **lead**. A Texas file (DOI 10.7910/DVN/JL8VUJ) was found only on a mirror site.

---

## Phase 4: Missing districts inside states that are already in the data

These states count as present, but single districts are left out because they don't match the official totals
or aren't in the file. Each one leaves a blank spot on the map but does not change the state counts above.

| Year | Districts | Next step |
|---|---|---|
| 2002 | ID-02, OH-10, OH-11 missing; NM-02, WV-03 left out | Check the results repo and the state canvass (0.1) |
| 2006 | NY-15, TX-23 missing; MO-08, NY-14 left out | NY-14 is about double the official count, so it looks like a parser fix. The rest go through 0.1 |
| 2010 | IA-02 missing; CT-02, CT-03, NE-03, OH-05, OH-06, OH-17, OH-18, WA-06, WA-09 left out | CT through 0.2. OH's four dropped districts look like one pattern: try the results-repo file for Ohio |
| 2014 | IN-03, KY-03, NC-12 left out | NC-12 is exactly double the official count: look for a duplicated vote-type row (*fix*) |
| 2018 | ME-02, NY-18, NY-21 missing; NY-25 left out | Maine town-level first-round results; NY State Board of Elections certified results (0.1) |
| 2018 | NY-04, NY-22 kept, but off by 3–7% | Same NY source; swap them in if it matches |
| 2022 | IN-01 to IN-09 | See 1.3 |
| 2022 | AR-01, TX-11, TX-14 kept, but off by under 4% | Low priority; check whether an absentee or provisional vote type is missing |
| 2018/2022 | WI-04 2018 and CA-02 2022 differ from the FEC on a party | Look at each state's own canvass to decide which file is right; nothing needs fetching if MEDSL is correct |

---

## Decisions for you

**D1. Alaska.** Alaska reports results by state House district, not by borough, so no source has county-level
results. The options:
- **(a)** Show Alaska as one area with its statewide at-large result. This is quick, but it is coarser than the rest of the map.
- **(b)** Assign each precinct to a borough using precinct boundary files. This is more accurate, but it takes days of work and the boundaries change each decade.
- **(c)** Leave Alaska blank, as now.

(a) would add 6 swing pairs and close the last 2018/2022 gap.

**D2. Sources that need a sign-up form.** The Harvard Election Data Archive (3c) and MEDSL's 1976–2024 file are on
Harvard Dataverse, which may ask for a guestbook form with personal details. I won't fill that in for you. If you
download the files yourself into `data_manual/` (0.1), the build can use them like any other source.

**D3. Paid sources stay out.** Dave Leip's Atlas and CQ Press have complete county-level House results, but
`DATA_SOURCES.md` limits this project to free sources. The plan keeps that rule unless you change it.

**D4. When a state counts as present.** Right now a state stays in if at least half its districts match. A
stricter rule, such as 80% or every district, would make the map more reliable, but it would drop some states. This
matters most for Indiana 2022 until 1.3 is done.

---

## Suggested order

1. **Phase 0.1** (folder for hand-downloaded files) and **0.3** (gap ranking): small code changes that make everything else easier.
2. **1.3** Indiana 2022, plus the 2026 refresh each month from January 2027.
3. **Phase 2**: 10 pairs.
4. **0.2** ElectionStats reader, then VT, NH, VA and CT: about 11 pairs.
5. **3a** fixes to files we already have: about 7 pairs.
6. **3c**, if you choose to use the Harvard archive (D2). Otherwise **3b**, one state at a time, redoing the ranking after each.
7. **Phase 4** district holes, alongside the rest.
8. **1.2** official 2026 check, once the FEC file appears.

If all of Phases 1–3 succeed, the total would be about 290 pairs, up from 184. That is roughly 37 from 2026, 10
from Phase 2, about 11 from ElectionStats, about 7 from fixes, and the rest from the state archives.
