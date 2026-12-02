# midterms.csv build report

Built by `build_midterms.py` for 2002, 2006, 2010, 2014, 2018, 2022, 2026: MEDSL precinct returns for 2018 and 2022 (with gaps filled from OpenElections), OpenElections data and results repositories for the other years, MEDSL for 2026 states OpenElections lacks. The `source` column says which, per row.
Checked against official district totals: 2002 yes, 2006 yes, 2010 yes, 2014 yes, 2018 yes, 2022 yes, 2026 NO.

## Coverage

| State | 2002 | 2006 | 2010 | 2014 | 2018 | 2022 | 2026 |
|---|---|---|---|---|---|---|---|
| AL | ✗ | ✗ | ✗ | ✗ | ✓ | ✓ | ✓ |
| AK | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ |
| AZ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| AR | ✓ | ✗ | ✓ | ✓ | ✓ | ✓ | ✗ |
| CA | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✗ |
| CO | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✗ |
| CT | ✓ | ✓ | ✓ | ✗ | ✓ | ✓ | ✗ |
| DE | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| FL | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✗ |
| GA | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✗ |
| HI | ✗ | ✗ | ✗ | ✓ | ✓ | ✓ | ✗ |
| ID | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✗ |
| IL | ✗ | ✗ | ✓ | ✓ | ✓ | ✓ | ✗ |
| IN | ✗ | ✗ | ✗ | ✓ | ✓ | ✓ | ✗ |
| IA | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✗ |
| KS | ✗ | ✗ | ✗ | ✓ | ✓ | ✓ | ✗ |
| KY | ✗ | ✗ | ✓ | ✓ | ✓ | ✓ | ✓ |
| LA | ✗ | ✗ | ✗ | ✗ | ✓ | ✓ | ✗ |
| ME | ✗ | ✗ | ✗ | ✗ | ✓ | ✓ | ✗ |
| MD | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✗ |
| MA | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✗ |
| MI | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| MN | ✗ | ✗ | ✗ | ✓ | ✓ | ✓ | ✓ |
| MS | ✗ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| MO | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✗ |
| MT | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✗ |
| NE | ✗ | ✗ | ✓ | ✓ | ✓ | ✓ | ✗ |
| NV | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✗ |
| NH | ✗ | ✗ | ✗ | ✓ | ✓ | ✓ | ✗ |
| NJ | ✗ | ✗ | ✗ | ✓ | ✓ | ✓ | ✗ |
| NM | ✓ | ✗ | ✓ | ✓ | ✓ | ✓ | ✗ |
| NY | ✗ | ✓ | ✗ | ✓ | ✓ | ✓ | ✗ |
| NC | ✗ | ✓ | ✗ | ✓ | ✓ | ✓ | ✗ |
| ND | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✗ |
| OH | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✗ |
| OK | ✗ | ✗ | ✓ | ✓ | ✓ | ✓ | ✓ |
| OR | ✗ | ✓ | ✓ | ✓ | ✓ | ✓ | ✗ |
| PA | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✗ |
| RI | ✗ | ✗ | ✗ | ✓ | ✓ | ✓ | ✗ |
| SC | ✗ | ✗ | ✗ | ✓ | ✓ | ✓ | ✓ |
| SD | ✗ | ✗ | ✗ | ✓ | ✓ | ✓ | ✓ |
| TN | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✗ |
| TX | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✗ |
| UT | ✗ | ✗ | ✗ | ✗ | ✓ | ✓ | ✗ |
| VT | ✗ | ✗ | ✗ | ✓ | ✓ | ✓ | ✓ |
| VA | ✗ | ✗ | ✗ | ✓ | ✓ | ✓ | ✗ |
| WA | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✗ |
| WV | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✗ |
| WI | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✗ |
| WY | ✗ | ✗ | ✓ | ✓ | ✓ | ✓ | ✓ |

## County names matched by similarity

No exact match, so the closest county name was used:

- 'Dona Ana' -> Doña Ana (35013)
- 'Gd. Traverse' -> Grand Traverse (26055)
- 'Genessee' -> Genesee (36037)
- 'LaPort' -> LaPorte (18091)
- 'Wahkiukum' -> Wahkiakum (53069)

## Problems to know about

- AL 2002: no OpenElections files
- AK 2002: no OpenElections files
- FL-10 2002: unopposed, not on the ballot, so no county results
- FL-11 2002: unopposed, not on the ballot, so no county results
- FL-12 2002: unopposed, not on the ballot, so no county results
- FL-14 2002: unopposed, not on the ballot, so no county results
- FL-20 2002: unopposed, not on the ballot, so no county results
- FL-21 2002: unopposed, not on the ballot, so no county results
- FL 2002: 19 districts found, state has 25 seats
- HI 2002: no OpenElections files
- ID-02 2002: MISSING from the source file (official D 57,769, R 135,605)
- ID 2002: 1 districts found, state has 2 seats
- IL 2002: no OpenElections files
- IN 2002: LEFT OUT, best OpenElections file (20021105__in__general__county.csv) matches only 11% of districts' official totals
- KS 2002: no OpenElections files
- KY 2002: no OpenElections files
- LA 2002: no OpenElections files
- ME 2002: no OpenElections files
- MN 2002: no OpenElections files
- MS 2002: no OpenElections files
- NE 2002: no OpenElections files
- NH 2002: no OpenElections files
- NJ 2002: no OpenElections files
- NM-02 2002: DROPPED, differs from official: D 58,789 vs official 61,916; R 77,473 vs official 79,631
- NM 2002: 2 districts found, state has 3 seats
- NY 2002: LEFT OUT, best OpenElections file (2 per-county files) matches only 0% of districts' official totals
- NC 2002: OpenElections files have no U.S. House rows that could be read
- OH-10 2002: MISSING from the source file (official D 129,997, R 41,778)
- OH-11 2002: MISSING from the source file (official D 116,590, R 36,146)
- OH 2002: 16 districts found, state has 18 seats
- OK 2002: no OpenElections files
- OR 2002: LEFT OUT, best OpenElections file (22 per-county files) matches only 20% of districts' official totals
- RI 2002: no OpenElections files
- SC 2002: no OpenElections files
- SD 2002: no OpenElections files
- UT 2002: no OpenElections files
- VT 2002: no OpenElections files
- VA 2002: no OpenElections files
- WV-03 2002: DROPPED, no R votes in the source but thousands officially (would look uncontested)
- WV 2002: 2 districts found, state has 3 seats
- WY 2002: LEFT OUT, best OpenElections file (20021105__wy__general__county.csv) matches only 0% of districts' official totals
- AL 2006: no OpenElections files
- AK 2006: no OpenElections files
- AR 2006: no OpenElections files
- FL-02 2006: unopposed, not on the ballot, so no county results
- FL-03 2006: unopposed, not on the ballot, so no county results
- FL-19 2006: unopposed, not on the ballot, so no county results
- FL-20 2006: unopposed, not on the ballot, so no county results
- FL-23 2006: unopposed, not on the ballot, so no county results
- FL 2006: 20 districts found, state has 25 seats
- HI 2006: no OpenElections files
- IL 2006: no OpenElections files
- IN 2006: no OpenElections files
- KS 2006: no OpenElections files
- KY 2006: no OpenElections files
- LA 2006: OpenElections files have no U.S. House rows that could be read
- ME 2006: no OpenElections files
- MN 2006: no OpenElections files
- MO-08 2006: DROPPED, differs from official: D 51,241 vs official 57,557; R 144,411 vs official 156,164
- MO 2006: 8 districts found, state has 9 seats
- NE 2006: no OpenElections files
- NH 2006: no OpenElections files
- NJ 2006: no OpenElections files
- NM 2006: no OpenElections files
- NY-14 2006: DROPPED, differs from official: D 223,498 vs official 119,582; R 28,561 vs official 21,969
- NY-15 2006: MISSING from the source file (official D 103,916, R 6,592)
- NY 2006: 27 districts found, state has 29 seats
- OK 2006: no OpenElections files
- RI 2006: no OpenElections files
- SC 2006: OpenElections files have no U.S. House rows that could be read
- SD 2006: no OpenElections files
- TX-23 2006: MISSING from the source file (official D 38,256, R 32,217)
- TX 2006: 27 districts found, state has 32 seats
- UT 2006: no OpenElections files
- VT 2006: no OpenElections files
- VA 2006: OpenElections files have no U.S. House rows that could be read
- WY 2006: LEFT OUT, best OpenElections file (results repo: 20061107__wy__general__precinct__raw.csv) matches only 0% of districts' official totals
- AL 2010: no OpenElections files
- AK 2010: no OpenElections files
- CT 2010: 11,285 votes in places not matched to a county: (blank) (11,285)
- CT-02 2010: DROPPED, differs from official: D 141,515 vs official 147,748; R 91,370 vs official 95,671
- CT-03 2010: DROPPED, differs from official: D 131,710 vs official 143,565; R 73,782 vs official 74,107
- CT 2010: 3 districts found, state has 5 seats
- FL-21 2010: unopposed, not on the ballot, so no county results
- FL 2010: 24 districts found, state has 25 seats
- HI 2010: LEFT OUT, best OpenElections file (20101102__hi__general__precinct.csv) matches only 0% of districts' official totals
- IN 2010: LEFT OUT, best OpenElections file (20101102__in__general__county.csv) matches only 11% of districts' official totals
- IA 2010: 227,175 votes (write-ins and similar) have no district and are left out
- IA-02 2010: MISSING from the source file (official D 115,839, R 104,319)
- IA 2010: 4 districts found, state has 5 seats
- KS 2010: no OpenElections files
- LA 2010: OpenElections files have no U.S. House rows that could be read
- ME 2010: no OpenElections files
- MN 2010: no OpenElections files
- NE-03 2010: DROPPED, differs from official: D+R 147,195 vs official 167,243
- NE 2010: 2 districts found, state has 3 seats
- NH 2010: no OpenElections files
- NJ 2010: no OpenElections files
- NM 2010: 597,690 votes in places not matched to a county: (blank) (597,690)
- NY 2010: OpenElections files have no U.S. House rows that could be read
- NC 2010: OpenElections files have no U.S. House rows that could be read
- OH-05 2010: DROPPED, differs from official: D 57,813 vs official 54,919; R 149,220 vs official 140,703
- OH-06 2010: DROPPED, differs from official: D 112,668 vs official 92,823; R 122,537 vs official 103,170
- OH-17 2010: DROPPED, differs from official: D 130,427 vs official 102,758; R 64,658 vs official 57,352
- OH-18 2010: DROPPED, differs from official: D 96,772 vs official 80,756; R 112,568 vs official 107,426
- OH 2010: 14 districts found, state has 18 seats
- OK-04 2010: unopposed, not on the ballot, so no county results
- OK 2010: 4 districts found, state has 5 seats
- RI 2010: LEFT OUT, best OpenElections file (20101102__ri__general__town.csv) matches only 0% of districts' official totals
- SC 2010: no OpenElections files
- SD 2010: no OpenElections files
- UT 2010: no OpenElections files
- VT 2010: no OpenElections files
- VA 2010: OpenElections files have no U.S. House rows that could be read
- WA 2010: 4,617 votes (write-ins and similar) have no district and are left out
- WA-06 2010: DROPPED, differs from official: D 146,957 vs official 151,873; R 106,766 vs official 109,800
- WA-09 2010: DROPPED, differs from official: D 106,056 vs official 123,743; R 122,871 vs official 101,851
- WA 2010: 7 districts found, state has 9 seats
- AL 2014: LEFT OUT, best OpenElections file (20141104__al__general__precinct.csv) matches only 29% of districts' official totals
- AK 2014: OpenElections files have no U.S. House rows that could be read
- CT 2014: LEFT OUT, best OpenElections file (49 per-county files) matches only 0% of districts' official totals
- FL-12 2014: unopposed, not on the ballot, so no county results
- FL-14 2014: unopposed, not on the ballot, so no county results
- FL-25 2014: unopposed, not on the ballot, so no county results
- FL-27 2014: unopposed, not on the ballot, so no county results
- FL 2014: 23 districts found, state has 27 seats
- IN-03 2014: DROPPED, differs from official: D 39,771 vs official 39,771; R 102,889 vs official 97,892
- IN 2014: 8 districts found, state has 9 seats
- KY-03 2014: DROPPED, differs from official: D 151,979 vs official 157,056; R 84,348 vs official 87,981
- KY 2014: 5 districts found, state has 6 seats
- LA 2014: no OpenElections files
- ME 2014: no OpenElections files
- NC-12 2014: DROPPED, differs from official: D 257,764 vs official 130,096; R 84,146 vs official 42,568
- NC 2014: 12 districts found, state has 13 seats
- OK-01 2014: unopposed, not on the ballot, so no county results
- OK 2014: 4 districts found, state has 5 seats
- UT 2014: LEFT OUT, best OpenElections file (25 per-county files) matches only 0% of districts' official totals
- AK 2018: 282,166 votes have no county code and are left out
- FL-10 2018: unopposed, not on the ballot, so no county results
- FL-14 2018: unopposed, not on the ballot, so no county results
- FL-21 2018: unopposed, not on the ballot, so no county results
- FL-24 2018: unopposed, not on the ballot, so no county results
- FL 2018: 23 districts found, state has 27 seats
- IN 2018: 16 votes (write-ins and similar) have no district and are left out
- IN 2018: district(s) 03, 08, 09 taken from OpenElections (20181106__in__general__county.csv), because the MEDSL file is missing them or differs from the official totals
- ME-02 2018: MISSING from the source file (official D 132,013, R 134,184)
- ME 2018: 1 districts found, state has 2 seats
- NJ 2018: district(s) 06, 08, 12 taken from OpenElections (20181106__nj__general__county.csv), because the MEDSL file is missing them or differs from the official totals
- NY 2018: 23 votes (write-ins and similar) have no district and are left out
- NY 2018: district(s) 20 taken from OpenElections (62 per-county files), because the MEDSL file is missing them or differs from the official totals
- NY-04 2018: kept, but differs from official: D 155,009 vs official 159,535; R 97,117 vs official 100,571
- NY-18 2018: MISSING from the source file (official D 139,564, R 112,035)
- NY-21 2018: MISSING from the source file (official D 99,791, R 131,981)
- NY-22 2018: kept, but differs from official: D 133,485 vs official 127,715; R 132,830 vs official 123,242
- NY-25 2018: DROPPED, no D votes in the source but thousands officially (would look uncontested)
- NY 2018: 24 districts found, state has 27 seats
- RI 2018: 141 votes have no county code and are left out
- UT 2018: district(s) 01, 03 taken from OpenElections (20181106__ut__general__county.csv), because the MEDSL file is missing them or differs from the official totals
- WI-04 2018: kept, but differs from official: D 206,487 vs official 206,487; R 59,091 vs official 7,170
- AK 2022: 263,610 votes have no county code and are left out
- AZ 2022: 2 votes (write-ins and similar) have no district and are left out
- AR-01 2022: kept, but differs from official: D 52,374 vs official 54,598; R 151,845 vs official 153,774
- CA-02 2022: kept, but differs from official: D 229,720 vs official 308,749; R 79,029 vs official 0
- FL-05 2022: unopposed, not on the ballot, so no county results
- FL 2022: 27 districts found, state has 28 seats
- GA 2022: 14 votes have no county code and are left out
- IN-01 2022: kept, but differs from official: D 74,362 vs official 112,656; R 59,030 vs official 100,542
- IN-02 2022: kept, but differs from official: D 6,720 vs official 62,955; R 27,143 vs official 125,537
- IN-03 2022: kept, but differs from official: D 13,627 vs official 60,577; R 48,750 vs official 131,579
- IN-04 2022: kept, but differs from official: D 22,498 vs official 62,834; R 54,544 vs official 134,864
- IN-06 2022: kept, but differs from official: D 26,726 vs official 62,838; R 58,545 vs official 130,686
- IN-07 2022: MISSING from the source file (official D 117,309, R 53,631)
- IN-08 2022: kept, but differs from official: D 8,611 vs official 68,109; R 22,914 vs official 141,995
- IN-09 2022: kept, but differs from official: D 27,069 vs official 75,700; R 70,076 vs official 143,166
- IN 2022: 8 districts found, state has 9 seats
- LA-04 2022: unopposed, not on the ballot, so no county results
- LA 2022: 5 districts found, state has 6 seats
- MI 2022: district(s) 08 taken from OpenElections (20221108__mi__general__county.csv), because the MEDSL file is missing them or differs from the official totals
- NY 2022: district(s) 19, 21 taken from OpenElections (20221108__ny__general__precinct.csv), because the MEDSL file is missing them or differs from the official totals
- RI 2022: 175 votes have no county code and are left out
- TX-11 2022: kept, but differs from official: D 0 vs official 0; R 145,318 vs official 151,066
- TX-14 2022: kept, but differs from official: D 68,606 vs official 63,606; R 149,537 vs official 149,543
- WA 2022: 108 votes (write-ins and similar) have no district and are left out
- all states 2026: no official district totals available yet, so districts were not checked (add the year to FEC_YEARS once the FEC publishes its results)
- AK 2026: no OpenElections files
- AR 2026: no OpenElections files
- CA 2026: no OpenElections files
- CO 2026: no OpenElections files
- CT 2026: no OpenElections files
- FL 2026: no OpenElections files
- GA 2026: no OpenElections files
- HI 2026: no OpenElections files
- ID 2026: no OpenElections files
- IL 2026: no OpenElections files
- IN 2026: no OpenElections files
- IA 2026: no OpenElections files
- KS 2026: no OpenElections files
- KY 2026: 535 votes (write-ins and similar) have no district and are left out
- LA 2026: no OpenElections files
- ME 2026: no OpenElections files
- MD 2026: no OpenElections files
- MA 2026: no OpenElections files
- MO 2026: no OpenElections files
- MT 2026: no OpenElections files
- NE 2026: no OpenElections files
- NV 2026: no OpenElections files
- NH 2026: no OpenElections files
- NJ 2026: no OpenElections files
- NM 2026: no OpenElections files
- NY 2026: no OpenElections files
- NC 2026: no OpenElections files
- ND 2026: no OpenElections files
- OH 2026: no OpenElections files
- OR 2026: no OpenElections files
- PA 2026: no OpenElections files
- RI 2026: no OpenElections files
- TN 2026: no OpenElections files
- TX 2026: no OpenElections files
- UT 2026: no OpenElections files
- VA 2026: no OpenElections files
- WA 2026: no OpenElections files
- WV 2026: no OpenElections files
- WI 2026: no OpenElections files

## Per state

| Year | State | Source | File | Districts found | Seats | Uncontested districts | Counties |
|---|---|---|---|---|---|---|---|
| 2002 | AL | none |  | 0 | 7 | 0 | 0 |
| 2002 | AK | none |  | 0 | 1 | 0 | 0 |
| 2002 | AZ | OpenElections | 20021105__az__general.csv | 8 | 8 | 0 | 15 |
| 2002 | AR | OpenElections | 20021105__ar__general.csv | 4 | 4 | 2 | 75 |
| 2002 | CA | OpenElections | 2002/20021105__ca__general__house.csv | 53 | 53 | 2 | 58 |
| 2002 | CO | OpenElections | 20021105__co__general.csv | 7 | 7 | 0 | 64 |
| 2002 | CT | OpenElections | 20021105__ct__general__town.csv | 5 | 5 | 0 | 8 |
| 2002 | DE | OpenElections | 20021105__de__general__precinct.csv | 1 | 1 | 0 | 3 |
| 2002 | FL | OpenElections | results repo: 20021105__fl__general__county__raw.csv | 19 | 25 | 3 | 66 |
| 2002 | GA | OpenElections | 20021105__ga__general.csv | 13 | 13 | 3 | 159 |
| 2002 | HI | none |  | 0 | 2 | 0 | 0 |
| 2002 | ID | OpenElections | 20021105__id__general__county.csv | 1 | 2 | 0 | 19 |
| 2002 | IL | none |  | 0 | 19 | 0 | 0 |
| 2002 | IN | none | 20021105__in__general__county.csv | 0 | 9 | 0 | 0 |
| 2002 | IA | OpenElections | 20021105__ia__general__county.csv | 5 | 5 | 0 | 99 |
| 2002 | KS | none |  | 0 | 4 | 0 | 0 |
| 2002 | KY | none |  | 0 | 6 | 0 | 0 |
| 2002 | LA | none |  | 0 | 7 | 0 | 0 |
| 2002 | ME | none |  | 0 | 2 | 0 | 0 |
| 2002 | MD | OpenElections | results repo: 20021105__md__general__county__raw.csv | 8 | 8 | 0 | 24 |
| 2002 | MA | OpenElections | 20021105__ma__general__precinct.csv | 10 | 10 | 6 | 14 |
| 2002 | MI | OpenElections | 20021105__mi__general__precinct.csv | 15 | 15 | 2 | 83 |
| 2002 | MN | none |  | 0 | 8 | 0 | 0 |
| 2002 | MS | none |  | 0 | 4 | 0 | 0 |
| 2002 | MO | OpenElections | 20021105__mo__general__precinct.csv | 9 | 9 | 0 | 115 |
| 2002 | MT | OpenElections | 20021105__mt__general__county.csv | 1 | 1 | 0 | 56 |
| 2002 | NE | none |  | 0 | 3 | 0 | 0 |
| 2002 | NV | OpenElections | 17 per-county files | 3 | 3 | 0 | 17 |
| 2002 | NH | none |  | 0 | 2 | 0 | 0 |
| 2002 | NJ | none |  | 0 | 13 | 0 | 0 |
| 2002 | NM | OpenElections | 20021105__nm__general__county.csv | 2 | 3 | 1 | 18 |
| 2002 | NY | none | 2 per-county files | 0 | 29 | 0 | 0 |
| 2002 | NC | none |  | 0 | 13 | 0 | 0 |
| 2002 | ND | OpenElections | 20021105__nd__general__county.csv | 1 | 1 | 0 | 53 |
| 2002 | OH | OpenElections | 20021105__oh__general.csv | 16 | 18 | 1 | 88 |
| 2002 | OK | none |  | 0 | 5 | 0 | 0 |
| 2002 | OR | none | 22 per-county files | 0 | 5 | 0 | 0 |
| 2002 | PA | OpenElections | results repo: 20021105__pa__general__precinct__raw.csv | 19 | 19 | 6 | 67 |
| 2002 | RI | none |  | 0 | 2 | 0 | 0 |
| 2002 | SC | none |  | 0 | 6 | 0 | 0 |
| 2002 | SD | none |  | 0 | 1 | 0 | 0 |
| 2002 | TN | OpenElections | 20021105__tn__general__county.csv | 9 | 9 | 2 | 95 |
| 2002 | TX | OpenElections | 20021105__tx__general__county.csv | 32 | 32 | 9 | 254 |
| 2002 | UT | none |  | 0 | 3 | 0 | 0 |
| 2002 | VT | none |  | 0 | 1 | 0 | 0 |
| 2002 | VA | none |  | 0 | 11 | 0 | 0 |
| 2002 | WA | OpenElections | 20021105__wa__general.csv | 9 | 9 | 0 | 39 |
| 2002 | WV | OpenElections | 2002/20021105__wv__general__house.csv | 2 | 3 | 1 | 38 |
| 2002 | WI | OpenElections | results repo: 20021105__wi__general__precinct__raw.csv | 8 | 8 | 3 | 72 |
| 2002 | WY | none | 20021105__wy__general__county.csv | 0 | 1 | 0 | 0 |
| 2006 | AL | none |  | 0 | 7 | 0 | 0 |
| 2006 | AK | none |  | 0 | 1 | 0 | 0 |
| 2006 | AZ | OpenElections | 20061107__az__general.csv | 8 | 8 | 1 | 15 |
| 2006 | AR | none |  | 0 | 4 | 0 | 0 |
| 2006 | CA | OpenElections | 2006/20061107__ca__general__house.csv | 53 | 53 | 8 | 58 |
| 2006 | CO | OpenElections | 20061107__co__general__precinct.csv | 7 | 7 | 1 | 64 |
| 2006 | CT | OpenElections | 20061107__ct__general__town.csv | 5 | 5 | 0 | 8 |
| 2006 | DE | OpenElections | 20061107__de__general__precinct.csv | 1 | 1 | 0 | 3 |
| 2006 | FL | OpenElections | results repo: 20061107__fl__general__county__raw.csv | 20 | 25 | 2 | 55 |
| 2006 | GA | OpenElections | 20061107__ga__general.csv | 13 | 13 | 1 | 159 |
| 2006 | HI | none |  | 0 | 2 | 0 | 0 |
| 2006 | ID | OpenElections | 20061107__id__general__county.csv | 2 | 2 | 0 | 44 |
| 2006 | IL | none |  | 0 | 19 | 0 | 0 |
| 2006 | IN | none |  | 0 | 9 | 0 | 0 |
| 2006 | IA | OpenElections | 20061107__ia__general__county.csv | 5 | 5 | 0 | 99 |
| 2006 | KS | none |  | 0 | 4 | 0 | 0 |
| 2006 | KY | none |  | 0 | 6 | 0 | 0 |
| 2006 | LA | none |  | 0 | 7 | 0 | 0 |
| 2006 | ME | none |  | 0 | 2 | 0 | 0 |
| 2006 | MD | OpenElections | results repo: 20061107__md__general__county__raw.csv | 8 | 8 | 2 | 24 |
| 2006 | MA | OpenElections | 20061107__ma__general__precinct.csv | 10 | 10 | 7 | 14 |
| 2006 | MI | OpenElections | 20061107__mi__general__precinct.csv | 15 | 15 | 2 | 83 |
| 2006 | MN | none |  | 0 | 8 | 0 | 0 |
| 2006 | MS | OpenElections | 20061107__ms__general.csv | 4 | 4 | 1 | 82 |
| 2006 | MO | OpenElections | 20061107__mo__general.csv | 8 | 9 | 0 | 88 |
| 2006 | MT | OpenElections | 20061107__mt__general__county.csv | 1 | 1 | 0 | 56 |
| 2006 | NE | none |  | 0 | 3 | 0 | 0 |
| 2006 | NV | OpenElections | 20061107__nv__general__precinct.csv | 3 | 3 | 0 | 17 |
| 2006 | NH | none |  | 0 | 2 | 0 | 0 |
| 2006 | NJ | none |  | 0 | 13 | 0 | 0 |
| 2006 | NM | none |  | 0 | 3 | 0 | 0 |
| 2006 | NY | OpenElections | 20061107__ny__general.csv | 27 | 29 | 4 | 62 |
| 2006 | NC | OpenElections | results repo: 20061107__nc__general__precinct__raw.csv | 13 | 13 | 1 | 100 |
| 2006 | ND | OpenElections | 20061107__nd__general__county.csv | 1 | 1 | 0 | 53 |
| 2006 | OH | OpenElections | 20061107__OH__general__precinct.csv | 18 | 18 | 0 | 88 |
| 2006 | OK | none |  | 0 | 5 | 0 | 0 |
| 2006 | OR | OpenElections | 20061107__or__general.csv | 5 | 5 | 0 | 36 |
| 2006 | PA | OpenElections | 20061107__pa__general__county.csv | 19 | 19 | 2 | 67 |
| 2006 | RI | none |  | 0 | 2 | 0 | 0 |
| 2006 | SC | none |  | 0 | 6 | 0 | 0 |
| 2006 | SD | none |  | 0 | 1 | 0 | 0 |
| 2006 | TN | OpenElections | 20061107__tn__general__county.csv | 9 | 9 | 0 | 95 |
| 2006 | TX | OpenElections | 20061107__tx__general__county.csv | 27 | 32 | 5 | 205 |
| 2006 | UT | none |  | 0 | 3 | 0 | 0 |
| 2006 | VT | none |  | 0 | 1 | 0 | 0 |
| 2006 | VA | none |  | 0 | 11 | 0 | 0 |
| 2006 | WA | OpenElections | 20061107__wa__general.csv | 9 | 9 | 0 | 39 |
| 2006 | WV | OpenElections | 2006/20061107__wv__general__house.csv | 3 | 3 | 0 | 54 |
| 2006 | WI | OpenElections | results repo: 20061107__wi__general__precinct__raw.csv | 8 | 8 | 1 | 72 |
| 2006 | WY | none | results repo: 20061107__wy__general__precinct__raw.csv | 0 | 1 | 0 | 0 |
| 2010 | AL | none |  | 0 | 7 | 0 | 0 |
| 2010 | AK | none |  | 0 | 1 | 0 | 0 |
| 2010 | AZ | OpenElections | 20101102__az__general.csv | 8 | 8 | 0 | 15 |
| 2010 | AR | OpenElections | 20101102__ar__general.csv | 4 | 4 | 0 | 75 |
| 2010 | CA | OpenElections | 20101102__ca__general.csv | 53 | 53 | 2 | 58 |
| 2010 | CO | OpenElections | 20101102__co__general__precinct.csv | 7 | 7 | 0 | 64 |
| 2010 | CT | OpenElections | 20101102__ct__general__precinct.csv | 3 | 5 | 0 | 5 |
| 2010 | DE | OpenElections | 20101102__de__general__precinct.csv | 1 | 1 | 0 | 3 |
| 2010 | FL | OpenElections | results repo: 20101102__fl__general__county__raw.csv | 24 | 25 | 4 | 67 |
| 2010 | GA | OpenElections | 20101102__ga__general.csv | 13 | 13 | 3 | 159 |
| 2010 | HI | none | 20101102__hi__general__precinct.csv | 0 | 2 | 0 | 0 |
| 2010 | ID | OpenElections | 20101102__id__general__county.csv | 2 | 2 | 0 | 44 |
| 2010 | IL | OpenElections | 20101102__il__general__county.csv | 19 | 19 | 0 | 102 |
| 2010 | IN | none | 20101102__in__general__county.csv | 0 | 9 | 0 | 0 |
| 2010 | IA | OpenElections | 2010/20101102__ia__general__us_house_of_representatives__county.csv | 4 | 5 | 0 | 84 |
| 2010 | KS | none |  | 0 | 4 | 0 | 0 |
| 2010 | KY | OpenElections | 120 per-county files | 6 | 6 | 0 | 120 |
| 2010 | LA | none |  | 0 | 7 | 0 | 0 |
| 2010 | ME | none |  | 0 | 2 | 0 | 0 |
| 2010 | MD | OpenElections | results repo: 20101102__md__general__county__raw.csv | 8 | 8 | 0 | 24 |
| 2010 | MA | OpenElections | 20101102__ma__general__precinct.csv | 10 | 10 | 1 | 14 |
| 2010 | MI | OpenElections | 20101102__mi__general__precinct.csv | 15 | 15 | 0 | 83 |
| 2010 | MN | none |  | 0 | 8 | 0 | 0 |
| 2010 | MS | OpenElections | 20101102__ms__general.csv | 4 | 4 | 0 | 82 |
| 2010 | MO | OpenElections | 20101102__mo__general.csv | 9 | 9 | 1 | 115 |
| 2010 | MT | OpenElections | 20101102__mt__general__county.csv | 1 | 1 | 0 | 56 |
| 2010 | NE | OpenElections | 20101102__ne__general__precinct.csv | 2 | 3 | 0 | 25 |
| 2010 | NV | OpenElections | 20101102__nv__general__precinct.csv | 3 | 3 | 0 | 17 |
| 2010 | NH | none |  | 0 | 2 | 0 | 0 |
| 2010 | NJ | none |  | 0 | 13 | 0 | 0 |
| 2010 | NM | OpenElections | 20101102__nm__general.csv | 3 | 3 | 0 | 33 |
| 2010 | NY | none |  | 0 | 29 | 0 | 0 |
| 2010 | NC | none |  | 0 | 13 | 0 | 0 |
| 2010 | ND | OpenElections | 20101102__nd__general__county.csv | 1 | 1 | 0 | 53 |
| 2010 | OH | OpenElections | 20101102__oh__general__precinct.csv | 14 | 18 | 0 | 53 |
| 2010 | OK | OpenElections | 20101102__ok__general__precinct.csv | 4 | 5 | 1 | 63 |
| 2010 | OR | OpenElections | 20101102__or__general.csv | 5 | 5 | 0 | 36 |
| 2010 | PA | OpenElections | 20101102__pa__general__county.csv | 19 | 19 | 1 | 67 |
| 2010 | RI | none | 20101102__ri__general__town.csv | 0 | 2 | 0 | 0 |
| 2010 | SC | none |  | 0 | 6 | 0 | 0 |
| 2010 | SD | none |  | 0 | 1 | 0 | 0 |
| 2010 | TN | OpenElections | 20101102__tn__general__county.csv | 9 | 9 | 0 | 95 |
| 2010 | TX | OpenElections | 20101102__tx__general__county.csv | 32 | 32 | 6 | 254 |
| 2010 | UT | none |  | 0 | 3 | 0 | 0 |
| 2010 | VT | none |  | 0 | 1 | 0 | 0 |
| 2010 | VA | none |  | 0 | 11 | 0 | 0 |
| 2010 | WA | OpenElections | 20101102__wa__general__precinct.csv | 7 | 9 | 1 | 35 |
| 2010 | WV | OpenElections | results repo: 20101102__wv__general__county__raw.csv | 3 | 3 | 0 | 55 |
| 2010 | WI | OpenElections | results repo: 20101102__wi__general__precinct__raw.csv | 8 | 8 | 0 | 72 |
| 2010 | WY | OpenElections | 20101102__wy__general__county.csv | 1 | 1 | 0 | 23 |
| 2014 | AL | none | 20141104__al__general__precinct.csv | 0 | 7 | 0 | 0 |
| 2014 | AK | none |  | 0 | 1 | 0 | 0 |
| 2014 | AZ | OpenElections | 20141104__az__general.csv | 9 | 9 | 2 | 15 |
| 2014 | AR | OpenElections | 20141104__ar__general__precinct.csv | 4 | 4 | 1 | 74 |
| 2014 | CA | OpenElections | 20141104__ca__general.csv | 53 | 53 | 11 | 58 |
| 2014 | CO | OpenElections | 20141104__co__general.csv | 7 | 7 | 0 | 64 |
| 2014 | CT | none | 49 per-county files | 0 | 5 | 0 | 0 |
| 2014 | DE | OpenElections | 20141104__de__general__precinct.csv | 1 | 1 | 0 | 3 |
| 2014 | FL | OpenElections | 20141104__fl__general__precinct.csv | 23 | 27 | 3 | 66 |
| 2014 | GA | OpenElections | 20141104__ga__general__county-level.csv | 14 | 14 | 7 | 159 |
| 2014 | HI | OpenElections | 20141104__hi__general__precinct.csv | 2 | 2 | 0 | 4 |
| 2014 | ID | OpenElections | 20141104__id__general__county.csv | 2 | 2 | 0 | 44 |
| 2014 | IL | OpenElections | 20141104__il__general__county.csv | 18 | 18 | 0 | 102 |
| 2014 | IN | OpenElections | 20141104__in__general__county.csv | 8 | 9 | 0 | 82 |
| 2014 | IA | OpenElections | 20141104__ia__general__precinct.csv | 4 | 4 | 0 | 99 |
| 2014 | KS | OpenElections | 20141104__ks__general__precinct.csv | 4 | 4 | 0 | 105 |
| 2014 | KY | OpenElections | 120 per-county files | 5 | 6 | 0 | 120 |
| 2014 | LA | none |  | 0 | 6 | 0 | 0 |
| 2014 | ME | none |  | 0 | 2 | 0 | 0 |
| 2014 | MD | OpenElections | results repo: 20141104__md__general__county__raw.csv | 8 | 8 | 0 | 24 |
| 2014 | MA | OpenElections | 20141104__ma__general__precinct.csv | 9 | 9 | 6 | 14 |
| 2014 | MI | OpenElections | 20141104__mi__general__precinct.csv | 14 | 14 | 0 | 83 |
| 2014 | MN | OpenElections | 20141104__mn__general__county.csv | 8 | 8 | 0 | 87 |
| 2014 | MS | OpenElections | 20141104__ms__general.csv | 4 | 4 | 1 | 82 |
| 2014 | MO | OpenElections | 20141104__mo__general.csv | 8 | 8 | 0 | 115 |
| 2014 | MT | OpenElections | 20141104__mt__general__county.csv | 1 | 1 | 0 | 56 |
| 2014 | NE | OpenElections | 20141104__ne__general__precinct.csv | 3 | 3 | 0 | 93 |
| 2014 | NV | OpenElections | 20141104__nv__general__precinct.csv | 4 | 4 | 0 | 17 |
| 2014 | NH | OpenElections | 20141104__nh__general__town.csv | 2 | 2 | 0 | 10 |
| 2014 | NJ | OpenElections | 20141104__nj__general__county.csv | 12 | 12 | 0 | 21 |
| 2014 | NM | OpenElections | 20141104__nm__general__precinct.csv | 3 | 3 | 0 | 33 |
| 2014 | NY | OpenElections | 20141104__ny__general.csv | 27 | 27 | 10 | 62 |
| 2014 | NC | OpenElections | results repo: 2 files together | 12 | 13 | 1 | 100 |
| 2014 | ND | OpenElections | 20141104__nd__general__county.csv | 1 | 1 | 0 | 53 |
| 2014 | OH | OpenElections | 20141104__oh__general.csv | 16 | 16 | 1 | 88 |
| 2014 | OK | OpenElections | 20141104__ok__general__precinct.csv | 4 | 5 | 0 | 74 |
| 2014 | OR | OpenElections | 20141104__or__general__county.csv | 5 | 5 | 0 | 36 |
| 2014 | PA | OpenElections | 20141104__pa__general__county.csv | 18 | 18 | 3 | 67 |
| 2014 | RI | OpenElections | 20141104__ri__general__town.csv | 2 | 2 | 0 | 5 |
| 2014 | SC | OpenElections | 46 per-county files | 7 | 7 | 2 | 46 |
| 2014 | SD | OpenElections | 20141104__sd__general__county.csv | 1 | 1 | 0 | 66 |
| 2014 | TN | OpenElections | 20141104__tn__general__county.csv | 9 | 9 | 1 | 95 |
| 2014 | TX | OpenElections | 20141104__tx__general__county.csv | 36 | 36 | 13 | 254 |
| 2014 | UT | none | 25 per-county files | 0 | 4 | 0 | 0 |
| 2014 | VT | OpenElections | 20141104__vt__general.csv | 1 | 1 | 0 | 14 |
| 2014 | VA | OpenElections | results repo: 20141104__va__general__precinct__raw.csv | 11 | 11 | 3 | 133 |
| 2014 | WA | OpenElections | 20141104__wa__general__county.csv | 10 | 10 | 1 | 39 |
| 2014 | WV | OpenElections | 20141104__wv__general__county.csv | 3 | 3 | 0 | 55 |
| 2014 | WI | OpenElections | results repo: 20141104__wi__general__precinct__raw.csv | 8 | 8 | 0 | 72 |
| 2014 | WY | OpenElections | 20141104__wy__general__county.csv | 1 | 1 | 0 | 23 |
| 2018 | AL | MEDSL | precinct file | 7 | 7 | 1 | 67 |
| 2018 | AK | none | precinct file | 0 | 1 | 0 | 0 |
| 2018 | AZ | MEDSL | precinct file | 9 | 9 | 1 | 15 |
| 2018 | AR | MEDSL | precinct file | 4 | 4 | 0 | 75 |
| 2018 | CA | MEDSL | precinct file | 53 | 53 | 9 | 58 |
| 2018 | CO | MEDSL | precinct file | 7 | 7 | 0 | 64 |
| 2018 | CT | MEDSL | precinct file | 5 | 5 | 0 | 8 |
| 2018 | DE | MEDSL | precinct file | 1 | 1 | 0 | 3 |
| 2018 | FL | MEDSL | precinct file | 23 | 27 | 1 | 67 |
| 2018 | GA | MEDSL | precinct file | 14 | 14 | 2 | 159 |
| 2018 | HI | MEDSL | precinct file | 2 | 2 | 0 | 4 |
| 2018 | ID | MEDSL | precinct file | 2 | 2 | 0 | 44 |
| 2018 | IL | MEDSL | precinct file | 18 | 18 | 0 | 102 |
| 2018 | IN | MEDSL | precinct file | 9 | 9 | 0 | 92 |
| 2018 | IA | MEDSL | precinct file | 4 | 4 | 0 | 99 |
| 2018 | KS | MEDSL | precinct file | 4 | 4 | 0 | 105 |
| 2018 | KY | MEDSL | precinct file | 6 | 6 | 0 | 120 |
| 2018 | LA | MEDSL | precinct file | 6 | 6 | 1 | 64 |
| 2018 | ME | MEDSL | precinct file | 1 | 2 | 0 | 6 |
| 2018 | MD | MEDSL | precinct file | 8 | 8 | 0 | 24 |
| 2018 | MA | MEDSL | precinct file | 9 | 9 | 4 | 14 |
| 2018 | MI | MEDSL | precinct file | 14 | 14 | 1 | 83 |
| 2018 | MN | MEDSL | precinct file | 8 | 8 | 0 | 87 |
| 2018 | MS | MEDSL | precinct file | 4 | 4 | 1 | 82 |
| 2018 | MO | MEDSL | precinct file | 8 | 8 | 0 | 115 |
| 2018 | MT | MEDSL | precinct file | 1 | 1 | 0 | 56 |
| 2018 | NE | MEDSL | precinct file | 3 | 3 | 0 | 93 |
| 2018 | NV | MEDSL | precinct file | 4 | 4 | 0 | 17 |
| 2018 | NH | MEDSL | precinct file | 2 | 2 | 0 | 10 |
| 2018 | NJ | MEDSL | precinct file | 12 | 12 | 0 | 21 |
| 2018 | NM | MEDSL | precinct file | 3 | 3 | 0 | 33 |
| 2018 | NY | MEDSL | precinct file | 24 | 27 | 6 | 50 |
| 2018 | NC | MEDSL | precinct file | 13 | 13 | 1 | 100 |
| 2018 | ND | MEDSL | precinct file | 1 | 1 | 0 | 53 |
| 2018 | OH | MEDSL | precinct file | 16 | 16 | 0 | 88 |
| 2018 | OK | MEDSL | precinct file | 5 | 5 | 0 | 77 |
| 2018 | OR | MEDSL | precinct file | 5 | 5 | 0 | 36 |
| 2018 | PA | MEDSL | precinct file | 18 | 18 | 1 | 67 |
| 2018 | RI | MEDSL | precinct file | 2 | 2 | 0 | 5 |
| 2018 | SC | MEDSL | precinct file | 7 | 7 | 0 | 46 |
| 2018 | SD | MEDSL | precinct file | 1 | 1 | 0 | 66 |
| 2018 | TN | MEDSL | precinct file | 9 | 9 | 0 | 95 |
| 2018 | TX | MEDSL | precinct file | 36 | 36 | 4 | 254 |
| 2018 | UT | MEDSL | precinct file | 4 | 4 | 0 | 29 |
| 2018 | VT | MEDSL | precinct file | 1 | 1 | 0 | 14 |
| 2018 | VA | MEDSL | precinct file | 11 | 11 | 1 | 133 |
| 2018 | WA | MEDSL | precinct file | 10 | 10 | 2 | 39 |
| 2018 | WV | MEDSL | precinct file | 3 | 3 | 0 | 55 |
| 2018 | WI | MEDSL | precinct file | 8 | 8 | 1 | 72 |
| 2018 | WY | MEDSL | precinct file | 1 | 1 | 0 | 23 |
| 2022 | AL | MEDSL | precinct file | 7 | 7 | 2 | 67 |
| 2022 | AK | none | precinct file | 0 | 1 | 0 | 0 |
| 2022 | AZ | MEDSL | precinct file | 9 | 9 | 2 | 15 |
| 2022 | AR | MEDSL | precinct file | 4 | 4 | 0 | 74 |
| 2022 | CA | MEDSL | precinct file | 52 | 52 | 7 | 58 |
| 2022 | CO | MEDSL | precinct file | 8 | 8 | 0 | 64 |
| 2022 | CT | MEDSL | precinct file | 5 | 5 | 0 | 8 |
| 2022 | DE | MEDSL | precinct file | 1 | 1 | 0 | 3 |
| 2022 | FL | MEDSL | precinct file | 27 | 28 | 2 | 67 |
| 2022 | GA | MEDSL | precinct file | 14 | 14 | 0 | 159 |
| 2022 | HI | MEDSL | precinct file | 2 | 2 | 0 | 4 |
| 2022 | ID | MEDSL | precinct file | 2 | 2 | 0 | 43 |
| 2022 | IL | MEDSL | precinct file | 17 | 17 | 1 | 102 |
| 2022 | IN | MEDSL | precinct file | 8 | 9 | 0 | 38 |
| 2022 | IA | MEDSL | precinct file | 4 | 4 | 0 | 99 |
| 2022 | KS | MEDSL | precinct file | 4 | 4 | 0 | 105 |
| 2022 | KY | MEDSL | precinct file | 6 | 6 | 0 | 120 |
| 2022 | LA | MEDSL | precinct file | 5 | 6 | 1 | 49 |
| 2022 | ME | MEDSL | precinct file | 2 | 2 | 0 | 16 |
| 2022 | MD | MEDSL | precinct file | 8 | 8 | 0 | 24 |
| 2022 | MA | MEDSL | precinct file | 9 | 9 | 1 | 14 |
| 2022 | MI | MEDSL | precinct file | 13 | 13 | 0 | 83 |
| 2022 | MN | MEDSL | precinct file | 8 | 8 | 0 | 87 |
| 2022 | MS | MEDSL | precinct file | 4 | 4 | 0 | 82 |
| 2022 | MO | MEDSL | precinct file | 8 | 8 | 0 | 115 |
| 2022 | MT | MEDSL | precinct file | 2 | 2 | 0 | 56 |
| 2022 | NE | MEDSL | precinct file | 3 | 3 | 0 | 93 |
| 2022 | NV | MEDSL | precinct file | 4 | 4 | 0 | 17 |
| 2022 | NH | MEDSL | precinct file | 2 | 2 | 0 | 10 |
| 2022 | NJ | MEDSL | precinct file | 12 | 12 | 0 | 21 |
| 2022 | NM | MEDSL | precinct file | 3 | 3 | 0 | 33 |
| 2022 | NY | MEDSL | precinct file | 26 | 26 | 2 | 62 |
| 2022 | NC | MEDSL | precinct file | 14 | 14 | 0 | 100 |
| 2022 | ND | MEDSL | precinct file | 1 | 1 | 1 | 53 |
| 2022 | OH | MEDSL | precinct file | 15 | 15 | 0 | 88 |
| 2022 | OK | MEDSL | precinct file | 5 | 5 | 0 | 77 |
| 2022 | OR | MEDSL | precinct file | 6 | 6 | 0 | 36 |
| 2022 | PA | MEDSL | precinct file | 17 | 17 | 3 | 67 |
| 2022 | RI | MEDSL | precinct file | 2 | 2 | 0 | 5 |
| 2022 | SC | MEDSL | precinct file | 7 | 7 | 2 | 46 |
| 2022 | SD | MEDSL | precinct file | 1 | 1 | 1 | 66 |
| 2022 | TN | MEDSL | precinct file | 9 | 9 | 0 | 95 |
| 2022 | TX | MEDSL | precinct file | 38 | 38 | 6 | 254 |
| 2022 | UT | MEDSL | precinct file | 4 | 4 | 0 | 29 |
| 2022 | VT | MEDSL | precinct file | 1 | 1 | 0 | 14 |
| 2022 | VA | MEDSL | precinct file | 11 | 11 | 0 | 133 |
| 2022 | WA | MEDSL | precinct file | 10 | 10 | 0 | 39 |
| 2022 | WV | MEDSL | precinct file | 2 | 2 | 0 | 55 |
| 2022 | WI | MEDSL | precinct file | 8 | 8 | 2 | 72 |
| 2022 | WY | MEDSL | precinct file | 1 | 1 | 0 | 23 |
| 2026 | AL | OpenElections | 20261103__al__general__county.csv | 7 | 7 | 0 | 67 |
| 2026 | AK | none |  | 0 | 1 | 0 | 0 |
| 2026 | AZ | OpenElections | 20261103__az__general__county.csv | 9 | 9 | 0 | 15 |
| 2026 | AR | none |  | 0 | 4 | 0 | 0 |
| 2026 | CA | none |  | 0 | 52 | 0 | 0 |
| 2026 | CO | none |  | 0 | 8 | 0 | 0 |
| 2026 | CT | none |  | 0 | 5 | 0 | 0 |
| 2026 | DE | MEDSL | de26.csv | 1 | 1 | 0 | 3 |
| 2026 | FL | none |  | 0 | 28 | 0 | 0 |
| 2026 | GA | none |  | 0 | 14 | 0 | 0 |
| 2026 | HI | none |  | 0 | 2 | 0 | 0 |
| 2026 | ID | none |  | 0 | 2 | 0 | 0 |
| 2026 | IL | none |  | 0 | 17 | 0 | 0 |
| 2026 | IN | none |  | 0 | 9 | 0 | 0 |
| 2026 | IA | none |  | 0 | 4 | 0 | 0 |
| 2026 | KS | none |  | 0 | 4 | 0 | 0 |
| 2026 | KY | OpenElections | 118 per-county files | 6 | 6 | 0 | 98 |
| 2026 | LA | none |  | 0 | 6 | 0 | 0 |
| 2026 | ME | none |  | 0 | 2 | 0 | 0 |
| 2026 | MD | none |  | 0 | 8 | 0 | 0 |
| 2026 | MA | none |  | 0 | 9 | 0 | 0 |
| 2026 | MI | OpenElections | 64 per-county files | 13 | 13 | 0 | 64 |
| 2026 | MN | OpenElections | 20261103__mn__general__county.csv | 8 | 8 | 0 | 87 |
| 2026 | MS | OpenElections | 82 per-county files | 4 | 4 | 0 | 82 |
| 2026 | MO | none |  | 0 | 8 | 0 | 0 |
| 2026 | MT | none |  | 0 | 2 | 0 | 0 |
| 2026 | NE | none |  | 0 | 3 | 0 | 0 |
| 2026 | NV | none |  | 0 | 4 | 0 | 0 |
| 2026 | NH | none |  | 0 | 2 | 0 | 0 |
| 2026 | NJ | none |  | 0 | 12 | 0 | 0 |
| 2026 | NM | none |  | 0 | 3 | 0 | 0 |
| 2026 | NY | none |  | 0 | 26 | 0 | 0 |
| 2026 | NC | none |  | 0 | 14 | 0 | 0 |
| 2026 | ND | none |  | 0 | 1 | 0 | 0 |
| 2026 | OH | none |  | 0 | 15 | 0 | 0 |
| 2026 | OK | OpenElections | 20261103__ok__general__county.csv | 5 | 5 | 0 | 77 |
| 2026 | OR | none |  | 0 | 6 | 0 | 0 |
| 2026 | PA | none |  | 0 | 17 | 0 | 0 |
| 2026 | RI | none |  | 0 | 2 | 0 | 0 |
| 2026 | SC | OpenElections | 20261103__sc__general__county.csv | 7 | 7 | 0 | 46 |
| 2026 | SD | OpenElections | 20261103__sd__general__county.csv | 1 | 1 | 0 | 66 |
| 2026 | TN | none |  | 0 | 9 | 0 | 0 |
| 2026 | TX | none |  | 0 | 38 | 0 | 0 |
| 2026 | UT | none |  | 0 | 4 | 0 | 0 |
| 2026 | VT | MEDSL | vt26.csv | 1 | 1 | 0 | 14 |
| 2026 | VA | none |  | 0 | 11 | 0 | 0 |
| 2026 | WA | none |  | 0 | 10 | 0 | 0 |
| 2026 | WV | none |  | 0 | 2 | 0 | 0 |
| 2026 | WI | none |  | 0 | 8 | 0 | 0 |
| 2026 | WY | OpenElections | 20261103__wy__general__county.csv | 1 | 1 | 0 | 23 |
