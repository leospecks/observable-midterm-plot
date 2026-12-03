# midterms.csv build report

Built by `build_midterms.py` for 2002, 2006, 2010, 2014, 2018, 2022, 2026: MEDSL precinct returns for 2018 and 2022 (with gaps filled from OpenElections), OpenElections data and results repositories for the other years, Heideman county results for checked gaps, and MEDSL for 2026 states OpenElections lacks. The `source` column says which, per row.
Checked against official district totals: 2002 yes, 2006 yes, 2010 yes, 2014 yes, 2018 yes, 2022 yes, 2026 NO.

## Coverage

| State | 2002 | 2006 | 2010 | 2014 | 2018 | 2022 | 2026 |
|---|---|---|---|---|---|---|---|
| AL | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| AK | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ |
| AZ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| AR | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✗ |
| CA | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✗ |
| CO | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✗ |
| CT | ✓ | ✓ | ✓ | ✗ | ✓ | ✓ | ✗ |
| DE | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| FL | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✗ |
| GA | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✗ |
| HI | ✗ | ✗ | ✗ | ✓ | ✓ | ✓ | ✗ |
| ID | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✗ |
| IL | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✗ |
| IN | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✗ |
| IA | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✗ |
| KS | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✗ |
| KY | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| LA | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✗ |
| ME | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✗ |
| MD | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✗ |
| MA | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✗ |
| MI | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| MN | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| MS | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| MO | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✗ |
| MT | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✗ |
| NE | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✗ |
| NV | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✗ |
| NH | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✗ |
| NJ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✗ |
| NM | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✗ |
| NY | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✗ |
| NC | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✗ |
| ND | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✗ |
| OH | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✗ |
| OK | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| OR | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✗ |
| PA | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✗ |
| RI | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✗ |
| SC | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| SD | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| TN | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✗ |
| TX | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✗ |
| UT | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✗ |
| VT | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| VA | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✗ |
| WA | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✗ |
| WV | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✗ |
| WI | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✗ |
| WY | ✗ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |

## County names matched by similarity

No exact match, so the closest county name was used:

- 'Gd. Traverse' -> Grand Traverse (26055)
- 'Genessee' -> Genesee (36037)

## Problems to know about

- AL 2002: districts 01, 02, 03, 04, 05, 06, 07 filled from Heideman county results, checked against official totals
- AK 2002: no OpenElections files
- AZ 2002: districts 01, 02, 03, 04, 05, 06, 07, 08 filled from Heideman county results, checked against official totals
- AR 2002: districts 01, 02, 03, 04 filled from Heideman county results, checked against official totals
- CA 2002: districts 01, 02, 03, 04, 05, 06, 07, 08, 09, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53 filled from Heideman county results, checked against official totals
- CO 2002: districts 01, 02, 03, 04, 05, 06, 07 filled from Heideman county results, checked against official totals
- CT 2002: districts 01, 02, 03, 04, 05 filled from Heideman county results, checked against official totals
- DE 2002: districts 00 filled from Heideman county results, checked against official totals
- FL 2002: districts 01, 02, 03, 04, 05, 06, 07, 08, 09, 13, 15, 16, 17, 18, 19, 22, 23, 24, 25 filled from Heideman county results, checked against official totals
- FL-10 2002: unopposed, not on the ballot, so no county results
- FL-11 2002: unopposed, not on the ballot, so no county results
- FL-12 2002: unopposed, not on the ballot, so no county results
- FL-14 2002: unopposed, not on the ballot, so no county results
- FL-20 2002: unopposed, not on the ballot, so no county results
- FL-21 2002: unopposed, not on the ballot, so no county results
- FL 2002: 19 districts found, state has 25 seats
- GA 2002: districts 01, 02, 03, 04, 05, 06, 07, 08, 09, 10, 11, 12, 13 filled from Heideman county results, checked against official totals
- HI 2002: no OpenElections files
- ID 2002: districts 01, 02 filled from Heideman county results, checked against official totals
- IL 2002: districts 01, 02, 03, 04, 05, 06, 07, 08, 09, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19 filled from Heideman county results, checked against official totals
- IN 2002: districts 01, 02, 03, 04, 05, 06, 07, 08, 09 filled from Heideman county results, checked against official totals
- IA 2002: districts 01, 02, 03, 04, 05 filled from Heideman county results, checked against official totals
- KS 2002: districts 01, 02, 03, 04 filled from Heideman county results, checked against official totals
- KY 2002: districts 01, 02, 03, 04, 05, 06 filled from Heideman county results, checked against official totals
- LA 2002: districts 01, 02, 03, 04, 06, 07 filled from Heideman county results, checked against official totals
- LA-05 2002: MISSING from the source file (official D 144,265, R 211,709)
- LA 2002: 6 districts found, state has 7 seats
- ME 2002: districts 01, 02 filled from Heideman county results, checked against official totals
- MD 2002: districts 01, 02, 03, 04, 05, 06, 07, 08 filled from Heideman county results, checked against official totals
- MA 2002: districts 01, 02, 03, 04, 05, 06, 07, 08, 09, 10 filled from Heideman county results, checked against official totals
- MI 2002: districts 01, 02, 03, 04, 05, 06, 07, 08, 09, 10, 11, 12, 13, 14, 15 filled from Heideman county results, checked against official totals
- MN 2002: districts 01, 02, 04, 05, 06, 07, 08 filled from Heideman county results, checked against official totals
- MN-03 2002: MISSING from the source file (official D 295,909, R 0)
- MN 2002: 7 districts found, state has 8 seats
- MS 2002: districts 01, 02, 03, 04 filled from Heideman county results, checked against official totals
- MO 2002: districts 01, 02, 03, 04, 06, 07, 08, 09 filled from Heideman county results, checked against official totals
- MO-05 2002: MISSING from the source file (official D 122,645, R 60,245)
- MO 2002: 8 districts found, state has 9 seats
- MT 2002: districts 00 filled from Heideman county results, checked against official totals
- NE 2002: districts 01, 02, 03 filled from Heideman county results, checked against official totals
- NH 2002: districts 01, 02 filled from Heideman county results, checked against official totals
- NJ 2002: districts 01, 02, 03, 04, 05, 06, 07, 08, 09, 10, 11, 12, 13 filled from Heideman county results, checked against official totals
- NM 2002: districts 01, 02, 03 filled from Heideman county results, checked against official totals
- NY 2002: districts 01, 02, 03, 04, 06, 07, 08, 09, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29 filled from Heideman county results, checked against official totals
- NY-05 2002: MISSING from the source file (official D 75,810, R 0)
- NY 2002: 28 districts found, state has 29 seats
- NC 2002: districts 01, 02, 03, 04, 05, 06, 07, 08, 09, 10, 11, 12, 13 filled from Heideman county results, checked against official totals
- OH 2002: districts 01, 02, 03, 04, 05, 06, 07, 08, 09, 10, 11, 12, 13, 14, 15, 16, 17, 18 filled from Heideman county results, checked against official totals
- OK 2002: districts 01, 02, 03, 04, 05 filled from Heideman county results, checked against official totals
- OR 2002: districts 01, 02, 03, 04, 05 filled from Heideman county results, checked against official totals
- PA 2002: districts 01, 02, 03, 04, 05, 06, 07, 08, 09, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19 filled from Heideman county results, checked against official totals
- RI 2002: districts 01, 02 filled from Heideman county results, checked against official totals
- SC 2002: districts 02, 03, 04, 05, 06 filled from Heideman county results, checked against official totals
- SC-01 2002: MISSING from the source file (official D 0, R 127,562)
- SC 2002: 5 districts found, state has 6 seats
- SD 2002: districts 00 filled from Heideman county results, checked against official totals
- TN 2002: districts 01, 02, 03, 04, 05, 06, 07, 08, 09 filled from Heideman county results, checked against official totals
- TX 2002: districts 01, 02, 03, 04, 05, 06, 07, 08, 09, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32 filled from Heideman county results, checked against official totals
- UT 2002: districts 01, 02, 03 filled from Heideman county results, checked against official totals
- VT 2002: districts 00 filled from Heideman county results, checked against official totals
- VA 2002: districts 01, 02, 03, 04, 05, 06, 07, 08, 10, 11 filled from Heideman county results, checked against official totals
- VA-09 2002: MISSING from the source file (official D 100,075, R 0)
- VA 2002: 10 districts found, state has 11 seats
- WV 2002: districts 01, 02, 03 filled from Heideman county results, checked against official totals
- WI 2002: districts 01, 02, 03, 04, 05, 06, 07, 08 filled from Heideman county results, checked against official totals
- WY 2002: LEFT OUT, best OpenElections file (20021105__wy__general__county.csv) matches only 0% of districts' official totals
- AL 2006: districts 01, 02, 03, 04, 05, 06, 07 filled from Heideman county results, checked against official totals
- AK 2006: no OpenElections files
- AZ 2006: districts 01, 02, 03, 04, 05, 06, 07, 08 filled from Heideman county results, checked against official totals
- AR 2006: districts 01, 02, 03, 04 filled from Heideman county results, checked against official totals
- CA 2006: districts 01, 02, 03, 04, 05, 06, 07, 08, 09, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53 filled from Heideman county results, checked against official totals
- CO 2006: districts 01, 02, 03, 04, 05, 06, 07 filled from Heideman county results, checked against official totals
- CT 2006: districts 01, 02, 03, 04 filled from Heideman county results, checked against official totals
- CT-05 2006: MISSING from the source file (official D 122,980, R 94,824)
- CT 2006: 4 districts found, state has 5 seats
- DE 2006: districts 00 filled from Heideman county results, checked against official totals
- FL 2006: districts 01, 04, 05, 06, 07, 08, 09, 10, 11, 12, 13, 14, 15, 16, 17, 18, 21, 22, 24, 25 filled from Heideman county results, checked against official totals
- FL-02 2006: unopposed, not on the ballot, so no county results
- FL-03 2006: unopposed, not on the ballot, so no county results
- FL-19 2006: unopposed, not on the ballot, so no county results
- FL-20 2006: unopposed, not on the ballot, so no county results
- FL-23 2006: unopposed, not on the ballot, so no county results
- FL 2006: 20 districts found, state has 25 seats
- GA 2006: districts 01, 02, 03, 04, 05, 06, 07, 08, 09, 10, 11, 12, 13 filled from Heideman county results, checked against official totals
- HI 2006: no OpenElections files
- ID 2006: districts 01, 02 filled from Heideman county results, checked against official totals
- IL 2006: districts 01, 02, 03, 04, 05, 06, 07, 08, 09, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19 filled from Heideman county results, checked against official totals
- IN 2006: districts 01, 02, 03, 04, 05, 06, 07, 08, 09 filled from Heideman county results, checked against official totals
- IA 2006: districts 01, 02, 03, 04, 05 filled from Heideman county results, checked against official totals
- KS 2006: districts 01, 02, 03, 04 filled from Heideman county results, checked against official totals
- KY 2006: districts 01, 02, 03, 04, 05, 06 filled from Heideman county results, checked against official totals
- LA 2006: districts 01, 03, 04, 05, 06, 07 filled from Heideman county results, checked against official totals
- LA-02 2006: MISSING from the source file (official D 93,211, R 13,928)
- LA 2006: 6 districts found, state has 7 seats
- ME 2006: districts 01, 02 filled from Heideman county results, checked against official totals
- MD 2006: districts 01, 02, 03, 04, 05, 06, 07, 08 filled from Heideman county results, checked against official totals
- MA 2006: districts 01, 02, 03, 04, 05, 06, 07, 08, 09, 10 filled from Heideman county results, checked against official totals
- MI 2006: districts 01, 02, 03, 04, 05, 06, 07, 08, 09, 10, 11, 12, 13, 14, 15 filled from Heideman county results, checked against official totals
- MN 2006: districts 01, 02, 03, 04, 05, 06, 07, 08 filled from Heideman county results, checked against official totals
- MS 2006: districts 01, 02, 03, 04 filled from Heideman county results, checked against official totals
- MO 2006: districts 01, 02, 03, 04, 05, 06, 07, 09 filled from Heideman county results, checked against official totals
- MO-08 2006: MISSING from the source file (official D 57,557, R 156,164)
- MO 2006: 8 districts found, state has 9 seats
- MT 2006: districts 00 filled from Heideman county results, checked against official totals
- NE 2006: districts 01, 02, 03 filled from Heideman county results, checked against official totals
- NH 2006: districts 01, 02 filled from Heideman county results, checked against official totals
- NJ 2006: districts 01, 02, 03, 04, 05, 06, 07, 09, 10, 11, 12, 13 filled from Heideman county results, checked against official totals
- NJ-08 2006: MISSING from the source file (official D 97,568, R 39,053)
- NJ 2006: 12 districts found, state has 13 seats
- NM 2006: districts 01, 02, 03 filled from Heideman county results, checked against official totals
- NY 2006: districts 01, 02, 03, 04, 05, 06, 07, 08, 09, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29 filled from Heideman county results, checked against official totals
- NC 2006: districts 01, 02, 03, 04, 05, 06, 07, 08, 09, 10, 11, 12, 13 filled from Heideman county results, checked against official totals
- OH 2006: districts 01, 02, 03, 04, 05, 06, 07, 08, 09, 10, 11, 12, 13, 14, 15, 16, 17, 18 filled from Heideman county results, checked against official totals
- OK 2006: districts 01, 02, 03, 04, 05 filled from Heideman county results, checked against official totals
- OR 2006: districts 01, 02, 03, 04, 05 filled from Heideman county results, checked against official totals
- PA 2006: districts 01, 02, 03, 04, 05, 06, 07, 08, 09, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19 filled from Heideman county results, checked against official totals
- RI 2006: districts 01, 02 filled from Heideman county results, checked against official totals
- SC 2006: districts 02, 04, 05, 06 filled from Heideman county results, checked against official totals
- SC-01 2006: MISSING from the source file (official D 73,218, R 115,766)
- SC-03 2006: MISSING from the source file (official D 66,039, R 111,882)
- SC 2006: 4 districts found, state has 6 seats
- SD 2006: districts 00 filled from Heideman county results, checked against official totals
- TN 2006: districts 01, 02, 03, 04, 05, 06, 07, 08, 09 filled from Heideman county results, checked against official totals
- TX 2006: districts 01, 02, 03, 04, 05, 06, 07, 08, 09, 10, 11, 12, 13, 14, 16, 17, 18, 19, 20, 23, 24, 26, 27, 29, 30, 31, 32 filled from Heideman county results, checked against official totals
- TX-22 2006: MISSING from the source file (official D 76,775, R 0)
- TX 2006: 27 districts found, state has 32 seats
- UT 2006: districts 01, 02, 03 filled from Heideman county results, checked against official totals
- VT 2006: districts 00 filled from Heideman county results, checked against official totals
- VA 2006: districts 01, 02, 03, 04, 05, 06, 07, 08, 09, 10, 11 filled from Heideman county results, checked against official totals
- WV 2006: districts 01, 02, 03 filled from Heideman county results, checked against official totals
- WI 2006: districts 01, 02, 03, 04, 05, 06, 07, 08 filled from Heideman county results, checked against official totals
- WY 2006: districts 00 filled from Heideman county results, checked against official totals
- AL 2010: districts 01, 02, 03, 04, 05, 06, 07 filled from Heideman county results, checked against official totals
- AK 2010: no OpenElections files
- AZ 2010: districts 01, 02, 03, 04, 05, 06, 07, 08 filled from Heideman county results, checked against official totals
- AR 2010: districts 01, 02, 03, 04 filled from Heideman county results, checked against official totals
- CA 2010: districts 01, 02, 03, 04, 05, 06, 07, 08, 09, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53 filled from Heideman county results, checked against official totals
- CO 2010: districts 01, 02, 03, 04, 05, 06, 07 filled from Heideman county results, checked against official totals
- CT 2010: 11,285 votes in places not matched to a county: (blank) (11,285)
- CT-02 2010: DROPPED, differs from official: D 141,515 vs official 147,748; R 91,370 vs official 95,671
- CT-03 2010: DROPPED, differs from official: D 131,710 vs official 143,565; R 73,782 vs official 74,107
- CT 2010: 3 districts found, state has 5 seats
- DE 2010: districts 00 filled from Heideman county results, checked against official totals
- FL 2010: districts 01, 02, 03, 04, 05, 06, 07, 08, 09, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 22, 23, 24, 25 filled from Heideman county results, checked against official totals
- FL-21 2010: unopposed, not on the ballot, so no county results
- FL 2010: 24 districts found, state has 25 seats
- GA 2010: districts 01, 02, 03, 04, 05, 06, 07, 08, 09, 10, 11, 12, 13 filled from Heideman county results, checked against official totals
- HI 2010: LEFT OUT, best OpenElections file (20101102__hi__general__precinct.csv) matches only 0% of districts' official totals
- ID 2010: districts 01, 02 filled from Heideman county results, checked against official totals
- IL 2010: districts 01, 02, 03, 04, 05, 06, 07, 08, 09, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19 filled from Heideman county results, checked against official totals
- IN 2010: districts 01, 02, 03, 04, 05, 06, 07, 08, 09 filled from Heideman county results, checked against official totals
- IA 2010: districts 01, 03, 04, 05 filled from Heideman county results, checked against official totals
- IA-02 2010: MISSING from the source file (official D 115,839, R 104,319)
- IA 2010: 4 districts found, state has 5 seats
- KS 2010: districts 01, 02, 03, 04 filled from Heideman county results, checked against official totals
- KY 2010: districts 01, 02, 03, 04, 05, 06 filled from Heideman county results, checked against official totals
- LA 2010: districts 01, 02, 03, 04, 05, 06 filled from Heideman county results, checked against official totals
- LA-07 2010: unopposed, not on the ballot, so no county results
- LA 2010: 6 districts found, state has 7 seats
- ME 2010: districts 01, 02 filled from Heideman county results, checked against official totals
- MD 2010: districts 01, 02, 03, 04, 05, 06, 07, 08 filled from Heideman county results, checked against official totals
- MA 2010: districts 01, 02, 03, 04, 05, 06, 07, 08, 09, 10 filled from Heideman county results, checked against official totals
- MI 2010: districts 01, 02, 03, 04, 05, 06, 07, 08, 09, 10, 11, 12, 13, 14, 15 filled from Heideman county results, checked against official totals
- MN 2010: districts 01, 02, 03, 04, 05, 06, 07, 08 filled from Heideman county results, checked against official totals
- MS 2010: districts 01, 02, 03, 04 filled from Heideman county results, checked against official totals
- MO 2010: districts 01, 02, 03, 04, 05, 06, 07, 08, 09 filled from Heideman county results, checked against official totals
- MT 2010: districts 00 filled from Heideman county results, checked against official totals
- NE 2010: districts 01, 02 filled from Heideman county results, checked against official totals
- NE-03 2010: MISSING from the source file (official D 29,932, R 117,275)
- NE 2010: 2 districts found, state has 3 seats
- NH 2010: districts 01, 02 filled from Heideman county results, checked against official totals
- NJ 2010: districts 01, 02, 03, 04, 05, 06, 07, 08, 09, 10, 11, 12, 13 filled from Heideman county results, checked against official totals
- NM 2010: districts 01, 02, 03 filled from Heideman county results, checked against official totals
- NY 2010: districts 01, 02, 03, 04, 05, 06, 07, 08, 09, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 22, 23, 24, 25, 26, 27, 28, 29 filled from Heideman county results, checked against official totals
- NY-21 2010: MISSING from the source file (official D 124,889, R 95,752)
- NY 2010: 28 districts found, state has 29 seats
- NC 2010: districts 01, 02, 03, 04, 05, 06, 07, 08, 09, 10, 11, 12, 13 filled from Heideman county results, checked against official totals
- OH 2010: districts 01, 02, 03, 04, 05, 06, 07, 08, 09, 10, 11, 12, 13, 14, 15, 16, 17, 18 filled from Heideman county results, checked against official totals
- OK 2010: districts 01, 02, 03, 05 filled from Heideman county results, checked against official totals
- OK-04 2010: unopposed, not on the ballot, so no county results
- OK 2010: 4 districts found, state has 5 seats
- OR 2010: districts 01, 02, 03, 04, 05 filled from Heideman county results, checked against official totals
- PA 2010: districts 01, 02, 03, 04, 05, 06, 07, 08, 09, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19 filled from Heideman county results, checked against official totals
- RI 2010: districts 01, 02 filled from Heideman county results, checked against official totals
- SC 2010: districts 01, 02, 03, 04, 05, 06 filled from Heideman county results, checked against official totals
- SD 2010: districts 00 filled from Heideman county results, checked against official totals
- TN 2010: districts 01, 02, 03, 04, 05, 06, 07, 08, 09 filled from Heideman county results, checked against official totals
- TX 2010: districts 01, 02, 03, 04, 05, 06, 07, 08, 09, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32 filled from Heideman county results, checked against official totals
- UT 2010: districts 01, 02, 03 filled from Heideman county results, checked against official totals
- VT 2010: districts 00 filled from Heideman county results, checked against official totals
- VA 2010: districts 01, 02, 04, 05, 06, 07, 08, 09, 10, 11 filled from Heideman county results, checked against official totals
- VA-03 2010: MISSING from the source file (official D 114,754, R 44,553)
- VA 2010: 10 districts found, state has 11 seats
- WA 2010: districts 01, 02, 03, 04, 05, 06, 07, 08, 09 filled from Heideman county results, checked against official totals
- WV 2010: districts 01, 02, 03 filled from Heideman county results, checked against official totals
- WI 2010: districts 01, 02, 03, 04, 05, 06, 07, 08 filled from Heideman county results, checked against official totals
- WY 2010: districts 00 filled from Heideman county results, checked against official totals
- AL 2014: LEFT OUT, best OpenElections file (20141104__al__general__precinct.csv) matches only 29% of districts' official totals
- AL 2014: districts 01, 02, 05 filled from Heideman county results, checked against official totals
- AL-03 2014: MISSING from the source file (official D 52,816, R 103,558)
- AL-04 2014: MISSING from the source file (official D 0, R 132,831)
- AL-06 2014: MISSING from the source file (official D 42,291, R 135,945)
- AL-07 2014: MISSING from the source file (official D 133,687, R 0)
- AL 2014: 3 districts found, state has 7 seats
- AK 2014: OpenElections files have no U.S. House rows that could be read
- AZ 2014: districts 01, 02, 03, 04, 05, 06, 07, 08, 09 filled from Heideman county results, checked against official totals
- AR 2014: districts 01, 02, 03, 04 filled from Heideman county results, checked against official totals
- CA 2014: districts 01, 02, 03, 04, 05, 06, 07, 08, 09, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53 filled from Heideman county results, checked against official totals
- CT 2014: LEFT OUT, best OpenElections file (49 per-county files) matches only 0% of districts' official totals
- DE 2014: districts 00 filled from Heideman county results, checked against official totals
- FL 2014: districts 01, 02, 03, 04, 05, 06, 07, 08, 09, 10, 11, 13, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 26 filled from Heideman county results, checked against official totals
- FL-12 2014: unopposed, not on the ballot, so no county results
- FL-14 2014: unopposed, not on the ballot, so no county results
- FL-25 2014: unopposed, not on the ballot, so no county results
- FL-27 2014: unopposed, not on the ballot, so no county results
- FL 2014: 23 districts found, state has 27 seats
- GA 2014: districts 01, 02, 03, 04, 05, 06, 07, 08, 09, 10, 11, 12, 13, 14 filled from Heideman county results, checked against official totals
- ID 2014: districts 01, 02 filled from Heideman county results, checked against official totals
- IL 2014: districts 01, 02, 03, 04, 05, 06, 07, 08, 09, 10, 11, 12, 13, 14, 15, 16, 17, 18 filled from Heideman county results, checked against official totals
- IN 2014: districts 01, 02, 04, 05, 06, 07, 08, 09 filled from Heideman county results, checked against official totals
- IN-03 2014: MISSING from the source file (official D 39,771, R 97,892)
- IN 2014: 8 districts found, state has 9 seats
- KS 2014: districts 01, 02, 03, 04 filled from Heideman county results, checked against official totals
- KY 2014: districts 01, 02, 03, 04, 05, 06 filled from Heideman county results, checked against official totals
- LA 2014: districts 01, 02, 03, 04 filled from Heideman county results, checked against official totals
- LA-05 2014: MISSING from the source file (official D 75,006, R 247,211)
- LA-06 2014: MISSING from the source file (official D 95,127, R 234,200)
- LA 2014: 4 districts found, state has 6 seats
- ME 2014: districts 01, 02 filled from Heideman county results, checked against official totals
- MD 2014: districts 01, 02, 03, 04, 05, 06, 07, 08 filled from Heideman county results, checked against official totals
- MA 2014: districts 01, 02, 03, 04, 05, 06, 07, 08, 09 filled from Heideman county results, checked against official totals
- MI 2014: districts 01, 02, 03, 04, 05, 06, 07, 08, 09, 10, 11, 12, 13, 14 filled from Heideman county results, checked against official totals
- MN 2014: districts 01, 02, 03, 04, 05, 06, 07, 08 filled from Heideman county results, checked against official totals
- MS 2014: districts 01, 02, 03, 04 filled from Heideman county results, checked against official totals
- MO 2014: districts 01, 02, 03, 04, 06, 07, 08 filled from Heideman county results, checked against official totals
- MO-05 2014: MISSING from the source file (official D 79,256, R 69,071)
- MO 2014: 7 districts found, state has 8 seats
- MT 2014: districts 00 filled from Heideman county results, checked against official totals
- NE 2014: districts 01, 02, 03 filled from Heideman county results, checked against official totals
- NV 2014: districts 01, 02, 03, 04 filled from Heideman county results, checked against official totals
- NJ 2014: districts 01, 02, 03, 04, 05, 06, 07, 08, 09, 10, 11, 12 filled from Heideman county results, checked against official totals
- NM 2014: districts 01, 02, 03 filled from Heideman county results, checked against official totals
- NY 2014: districts 01, 02, 03, 04, 05, 06, 07, 08, 09, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27 filled from Heideman county results, checked against official totals
- NC 2014: districts 01, 02, 03, 04, 05, 06, 07, 08, 09, 10, 11, 13 filled from Heideman county results, checked against official totals
- NC-12 2014: MISSING from the source file (official D 130,096, R 42,568)
- NC 2014: 12 districts found, state has 13 seats
- OH 2014: districts 01, 02, 03, 04, 05, 06, 07, 08, 09, 10, 11, 12, 13, 14, 15, 16 filled from Heideman county results, checked against official totals
- OK 2014: districts 02, 03, 04, 05 filled from Heideman county results, checked against official totals
- OK-01 2014: unopposed, not on the ballot, so no county results
- OK 2014: 4 districts found, state has 5 seats
- OR 2014: districts 01, 02, 03, 04, 05 filled from Heideman county results, checked against official totals
- PA 2014: districts 01, 02, 03, 04, 05, 06, 07, 08, 09, 10, 11, 12, 13, 14, 15, 16, 17, 18 filled from Heideman county results, checked against official totals
- RI 2014: districts 01, 02 filled from Heideman county results, checked against official totals
- SC 2014: districts 01, 02, 03, 04, 06, 07 filled from Heideman county results, checked against official totals
- SC-05 2014: MISSING from the source file (official D 71,985, R 103,078)
- SC 2014: 6 districts found, state has 7 seats
- TN 2014: districts 01, 02, 03, 04, 05, 06, 07, 08, 09 filled from Heideman county results, checked against official totals
- TX 2014: districts 01, 02, 03, 04, 05, 06, 07, 08, 09, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36 filled from Heideman county results, checked against official totals
- UT 2014: districts 01, 02, 03, 04 filled from Heideman county results, checked against official totals
- VT 2014: districts 00 filled from Heideman county results, checked against official totals
- VA 2014: districts 01, 02, 03, 04, 05, 06, 07, 08, 09, 10, 11 filled from Heideman county results, checked against official totals
- WA 2014: districts 01, 02, 03, 04, 05, 06, 07, 08, 09, 10 filled from Heideman county results, checked against official totals
- WV 2014: districts 01, 02, 03 filled from Heideman county results, checked against official totals
- WI 2014: districts 01, 02, 03, 04, 05, 06, 07, 08 filled from Heideman county results, checked against official totals
- WY 2014: districts 00 filled from Heideman county results, checked against official totals
- AK 2018: 282,166 votes have no county code and are left out
- FL-10 2018: unopposed, not on the ballot, so no county results
- FL-14 2018: unopposed, not on the ballot, so no county results
- FL-21 2018: unopposed, not on the ballot, so no county results
- FL-24 2018: unopposed, not on the ballot, so no county results
- FL 2018: 23 districts found, state has 27 seats
- IN 2018: 16 votes (write-ins and similar) have no district and are left out
- IN 2018: districts 03, 08, 09 filled from Heideman county results, checked against official totals
- ME 2018: districts 02 filled from Heideman county results, checked against official totals
- NJ 2018: district(s) 06, 08, 12 taken from OpenElections (20181106__nj__general__county.csv), because the MEDSL file is missing them or differs from the official totals
- NY 2018: 23 votes (write-ins and similar) have no district and are left out
- NY 2018: districts 04, 18, 20, 21, 22, 25 filled from Heideman county results, checked against official totals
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
- IN 2022: districts 01, 02, 03, 04, 06, 07, 08, 09 filled from Heideman county results, checked against official totals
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
| 2002 | AL | Heideman | county results v1.0.0 | 7 | 7 | 3 | 67 |
| 2002 | AK | none |  | 0 | 1 | 0 | 0 |
| 2002 | AZ | Heideman | county results v1.0.0 | 8 | 8 | 0 | 15 |
| 2002 | AR | Heideman | county results v1.0.0 | 4 | 4 | 2 | 74 |
| 2002 | CA | Heideman | county results v1.0.0 | 53 | 53 | 2 | 58 |
| 2002 | CO | Heideman | county results v1.0.0 | 7 | 7 | 0 | 64 |
| 2002 | CT | Heideman | county results v1.0.0 | 5 | 5 | 0 | 8 |
| 2002 | DE | Heideman | county results v1.0.0 | 1 | 1 | 0 | 3 |
| 2002 | FL | Heideman | county results v1.0.0 | 19 | 25 | 3 | 66 |
| 2002 | GA | Heideman | county results v1.0.0 | 13 | 13 | 3 | 159 |
| 2002 | HI | none |  | 0 | 2 | 0 | 0 |
| 2002 | ID | Heideman | county results v1.0.0 | 2 | 2 | 0 | 44 |
| 2002 | IL | Heideman | county results v1.0.0 | 19 | 19 | 2 | 102 |
| 2002 | IN | Heideman | county results v1.0.0 | 9 | 9 | 0 | 92 |
| 2002 | IA | Heideman | county results v1.0.0 | 5 | 5 | 0 | 99 |
| 2002 | KS | Heideman | county results v1.0.0 | 4 | 4 | 1 | 105 |
| 2002 | KY | Heideman | county results v1.0.0 | 6 | 6 | 1 | 120 |
| 2002 | LA | Heideman | county results v1.0.0 | 6 | 7 | 4 | 46 |
| 2002 | ME | Heideman | county results v1.0.0 | 2 | 2 | 0 | 16 |
| 2002 | MD | Heideman | county results v1.0.0 | 8 | 8 | 0 | 24 |
| 2002 | MA | Heideman | county results v1.0.0 | 10 | 10 | 6 | 14 |
| 2002 | MI | Heideman | county results v1.0.0 | 15 | 15 | 2 | 83 |
| 2002 | MN | Heideman | county results v1.0.0 | 7 | 8 | 0 | 87 |
| 2002 | MS | Heideman | county results v1.0.0 | 4 | 4 | 0 | 82 |
| 2002 | MO | Heideman | county results v1.0.0 | 8 | 9 | 0 | 115 |
| 2002 | MT | Heideman | county results v1.0.0 | 1 | 1 | 0 | 56 |
| 2002 | NE | Heideman | county results v1.0.0 | 3 | 3 | 2 | 93 |
| 2002 | NV | OpenElections | 17 per-county files | 3 | 3 | 0 | 17 |
| 2002 | NH | Heideman | county results v1.0.0 | 2 | 2 | 0 | 10 |
| 2002 | NJ | Heideman | county results v1.0.0 | 13 | 13 | 1 | 21 |
| 2002 | NM | Heideman | county results v1.0.0 | 3 | 3 | 1 | 33 |
| 2002 | NY | Heideman | county results v1.0.0 | 28 | 29 | 6 | 62 |
| 2002 | NC | Heideman | county results v1.0.0 | 13 | 13 | 2 | 100 |
| 2002 | ND | OpenElections | 20021105__nd__general__county.csv | 1 | 1 | 0 | 53 |
| 2002 | OH | Heideman | county results v1.0.0 | 18 | 18 | 1 | 88 |
| 2002 | OK | Heideman | county results v1.0.0 | 5 | 5 | 1 | 77 |
| 2002 | OR | Heideman | county results v1.0.0 | 5 | 5 | 0 | 36 |
| 2002 | PA | Heideman | county results v1.0.0 | 19 | 19 | 6 | 67 |
| 2002 | RI | Heideman | county results v1.0.0 | 2 | 2 | 0 | 5 |
| 2002 | SC | Heideman | county results v1.0.0 | 5 | 6 | 2 | 45 |
| 2002 | SD | Heideman | county results v1.0.0 | 1 | 1 | 0 | 66 |
| 2002 | TN | Heideman | county results v1.0.0 | 9 | 9 | 2 | 95 |
| 2002 | TX | Heideman | county results v1.0.0 | 32 | 32 | 9 | 254 |
| 2002 | UT | Heideman | county results v1.0.0 | 3 | 3 | 0 | 29 |
| 2002 | VT | Heideman | county results v1.0.0 | 1 | 1 | 1 | 14 |
| 2002 | VA | Heideman | county results v1.0.0 | 10 | 11 | 6 | 110 |
| 2002 | WA | OpenElections | 20021105__wa__general.csv | 9 | 9 | 0 | 39 |
| 2002 | WV | Heideman | county results v1.0.0 | 3 | 3 | 1 | 54 |
| 2002 | WI | Heideman | county results v1.0.0 | 8 | 8 | 3 | 72 |
| 2002 | WY | none |  | 0 | 1 | 0 | 0 |
| 2006 | AL | Heideman | county results v1.0.0 | 7 | 7 | 3 | 67 |
| 2006 | AK | none |  | 0 | 1 | 0 | 0 |
| 2006 | AZ | Heideman | county results v1.0.0 | 8 | 8 | 1 | 15 |
| 2006 | AR | Heideman | county results v1.0.0 | 4 | 4 | 0 | 75 |
| 2006 | CA | Heideman | county results v1.0.0 | 53 | 53 | 8 | 58 |
| 2006 | CO | Heideman | county results v1.0.0 | 7 | 7 | 1 | 64 |
| 2006 | CT | Heideman | county results v1.0.0 | 4 | 5 | 0 | 8 |
| 2006 | DE | Heideman | county results v1.0.0 | 1 | 1 | 0 | 3 |
| 2006 | FL | Heideman | county results v1.0.0 | 20 | 25 | 2 | 55 |
| 2006 | GA | Heideman | county results v1.0.0 | 13 | 13 | 1 | 159 |
| 2006 | HI | none |  | 0 | 2 | 0 | 0 |
| 2006 | ID | Heideman | county results v1.0.0 | 2 | 2 | 0 | 44 |
| 2006 | IL | Heideman | county results v1.0.0 | 19 | 19 | 1 | 102 |
| 2006 | IN | Heideman | county results v1.0.0 | 9 | 9 | 0 | 92 |
| 2006 | IA | Heideman | county results v1.0.0 | 5 | 5 | 0 | 99 |
| 2006 | KS | Heideman | county results v1.0.0 | 4 | 4 | 0 | 105 |
| 2006 | KY | Heideman | county results v1.0.0 | 6 | 6 | 1 | 120 |
| 2006 | LA | Heideman | county results v1.0.0 | 6 | 7 | 1 | 64 |
| 2006 | ME | Heideman | county results v1.0.0 | 2 | 2 | 0 | 16 |
| 2006 | MD | Heideman | county results v1.0.0 | 8 | 8 | 2 | 24 |
| 2006 | MA | Heideman | county results v1.0.0 | 10 | 10 | 7 | 14 |
| 2006 | MI | Heideman | county results v1.0.0 | 15 | 15 | 2 | 83 |
| 2006 | MN | Heideman | county results v1.0.0 | 8 | 8 | 0 | 87 |
| 2006 | MS | Heideman | county results v1.0.0 | 4 | 4 | 1 | 82 |
| 2006 | MO | Heideman | county results v1.0.0 | 8 | 9 | 0 | 88 |
| 2006 | MT | Heideman | county results v1.0.0 | 1 | 1 | 0 | 56 |
| 2006 | NE | Heideman | county results v1.0.0 | 3 | 3 | 0 | 93 |
| 2006 | NV | OpenElections | 20061107__nv__general__precinct.csv | 3 | 3 | 0 | 17 |
| 2006 | NH | Heideman | county results v1.0.0 | 2 | 2 | 0 | 10 |
| 2006 | NJ | Heideman | county results v1.0.0 | 12 | 13 | 2 | 21 |
| 2006 | NM | Heideman | county results v1.0.0 | 3 | 3 | 0 | 33 |
| 2006 | NY | Heideman | county results v1.0.0 | 29 | 29 | 4 | 62 |
| 2006 | NC | Heideman | county results v1.0.0 | 13 | 13 | 1 | 100 |
| 2006 | ND | OpenElections | 20061107__nd__general__county.csv | 1 | 1 | 0 | 53 |
| 2006 | OH | Heideman | county results v1.0.0 | 18 | 18 | 0 | 88 |
| 2006 | OK | Heideman | county results v1.0.0 | 5 | 5 | 0 | 77 |
| 2006 | OR | Heideman | county results v1.0.0 | 5 | 5 | 0 | 36 |
| 2006 | PA | Heideman | county results v1.0.0 | 19 | 19 | 2 | 67 |
| 2006 | RI | Heideman | county results v1.0.0 | 2 | 2 | 1 | 5 |
| 2006 | SC | Heideman | county results v1.0.0 | 4 | 6 | 0 | 37 |
| 2006 | SD | Heideman | county results v1.0.0 | 1 | 1 | 0 | 66 |
| 2006 | TN | Heideman | county results v1.0.0 | 9 | 9 | 0 | 95 |
| 2006 | TX | Heideman | county results v1.0.0 | 27 | 32 | 4 | 222 |
| 2006 | UT | Heideman | county results v1.0.0 | 3 | 3 | 0 | 29 |
| 2006 | VT | Heideman | county results v1.0.0 | 1 | 1 | 0 | 14 |
| 2006 | VA | Heideman | county results v1.0.0 | 11 | 11 | 3 | 133 |
| 2006 | WA | OpenElections | 20061107__wa__general.csv | 9 | 9 | 0 | 39 |
| 2006 | WV | Heideman | county results v1.0.0 | 3 | 3 | 0 | 54 |
| 2006 | WI | Heideman | county results v1.0.0 | 8 | 8 | 1 | 72 |
| 2006 | WY | Heideman | county results v1.0.0 | 1 | 1 | 0 | 23 |
| 2010 | AL | Heideman | county results v1.0.0 | 7 | 7 | 3 | 67 |
| 2010 | AK | none |  | 0 | 1 | 0 | 0 |
| 2010 | AZ | Heideman | county results v1.0.0 | 8 | 8 | 0 | 15 |
| 2010 | AR | Heideman | county results v1.0.0 | 4 | 4 | 0 | 75 |
| 2010 | CA | Heideman | county results v1.0.0 | 53 | 53 | 2 | 58 |
| 2010 | CO | Heideman | county results v1.0.0 | 7 | 7 | 0 | 64 |
| 2010 | CT | OpenElections | 20101102__ct__general__precinct.csv | 3 | 5 | 0 | 5 |
| 2010 | DE | Heideman | county results v1.0.0 | 1 | 1 | 0 | 3 |
| 2010 | FL | Heideman | county results v1.0.0 | 24 | 25 | 4 | 67 |
| 2010 | GA | Heideman | county results v1.0.0 | 13 | 13 | 3 | 159 |
| 2010 | HI | none |  | 0 | 2 | 0 | 0 |
| 2010 | ID | Heideman | county results v1.0.0 | 2 | 2 | 0 | 44 |
| 2010 | IL | Heideman | county results v1.0.0 | 19 | 19 | 0 | 102 |
| 2010 | IN | Heideman | county results v1.0.0 | 9 | 9 | 0 | 92 |
| 2010 | IA | Heideman | county results v1.0.0 | 4 | 5 | 0 | 84 |
| 2010 | KS | Heideman | county results v1.0.0 | 4 | 4 | 0 | 105 |
| 2010 | KY | Heideman | county results v1.0.0 | 6 | 6 | 0 | 120 |
| 2010 | LA | Heideman | county results v1.0.0 | 6 | 7 | 1 | 57 |
| 2010 | ME | Heideman | county results v1.0.0 | 2 | 2 | 0 | 16 |
| 2010 | MD | Heideman | county results v1.0.0 | 8 | 8 | 0 | 24 |
| 2010 | MA | Heideman | county results v1.0.0 | 10 | 10 | 1 | 14 |
| 2010 | MI | Heideman | county results v1.0.0 | 15 | 15 | 0 | 83 |
| 2010 | MN | Heideman | county results v1.0.0 | 8 | 8 | 0 | 87 |
| 2010 | MS | Heideman | county results v1.0.0 | 4 | 4 | 0 | 82 |
| 2010 | MO | Heideman | county results v1.0.0 | 9 | 9 | 1 | 115 |
| 2010 | MT | Heideman | county results v1.0.0 | 1 | 1 | 0 | 56 |
| 2010 | NE | Heideman | county results v1.0.0 | 2 | 3 | 0 | 25 |
| 2010 | NV | OpenElections | 20101102__nv__general__precinct.csv | 3 | 3 | 0 | 17 |
| 2010 | NH | Heideman | county results v1.0.0 | 2 | 2 | 0 | 10 |
| 2010 | NJ | Heideman | county results v1.0.0 | 13 | 13 | 0 | 21 |
| 2010 | NM | Heideman | county results v1.0.0 | 3 | 3 | 0 | 33 |
| 2010 | NY | Heideman | county results v1.0.0 | 28 | 29 | 1 | 58 |
| 2010 | NC | Heideman | county results v1.0.0 | 13 | 13 | 0 | 100 |
| 2010 | ND | OpenElections | 20101102__nd__general__county.csv | 1 | 1 | 0 | 53 |
| 2010 | OH | Heideman | county results v1.0.0 | 18 | 18 | 0 | 88 |
| 2010 | OK | Heideman | county results v1.0.0 | 4 | 5 | 1 | 63 |
| 2010 | OR | Heideman | county results v1.0.0 | 5 | 5 | 0 | 36 |
| 2010 | PA | Heideman | county results v1.0.0 | 19 | 19 | 1 | 67 |
| 2010 | RI | Heideman | county results v1.0.0 | 2 | 2 | 0 | 5 |
| 2010 | SC | Heideman | county results v1.0.0 | 6 | 6 | 0 | 46 |
| 2010 | SD | Heideman | county results v1.0.0 | 1 | 1 | 0 | 66 |
| 2010 | TN | Heideman | county results v1.0.0 | 9 | 9 | 0 | 95 |
| 2010 | TX | Heideman | county results v1.0.0 | 32 | 32 | 6 | 254 |
| 2010 | UT | Heideman | county results v1.0.0 | 3 | 3 | 0 | 29 |
| 2010 | VT | Heideman | county results v1.0.0 | 1 | 1 | 0 | 14 |
| 2010 | VA | Heideman | county results v1.0.0 | 10 | 11 | 1 | 129 |
| 2010 | WA | Heideman | county results v1.0.0 | 9 | 9 | 1 | 39 |
| 2010 | WV | Heideman | county results v1.0.0 | 3 | 3 | 0 | 55 |
| 2010 | WI | Heideman | county results v1.0.0 | 8 | 8 | 0 | 72 |
| 2010 | WY | Heideman | county results v1.0.0 | 1 | 1 | 0 | 23 |
| 2014 | AL | Heideman | county results v1.0.0 | 3 | 7 | 1 | 26 |
| 2014 | AK | none |  | 0 | 1 | 0 | 0 |
| 2014 | AZ | Heideman | county results v1.0.0 | 9 | 9 | 2 | 15 |
| 2014 | AR | Heideman | county results v1.0.0 | 4 | 4 | 1 | 74 |
| 2014 | CA | Heideman | county results v1.0.0 | 53 | 53 | 11 | 58 |
| 2014 | CO | OpenElections | 20141104__co__general.csv | 7 | 7 | 0 | 64 |
| 2014 | CT | none |  | 0 | 5 | 0 | 0 |
| 2014 | DE | Heideman | county results v1.0.0 | 1 | 1 | 0 | 3 |
| 2014 | FL | Heideman | county results v1.0.0 | 23 | 27 | 3 | 66 |
| 2014 | GA | Heideman | county results v1.0.0 | 14 | 14 | 7 | 159 |
| 2014 | HI | OpenElections | 20141104__hi__general__precinct.csv | 2 | 2 | 0 | 4 |
| 2014 | ID | Heideman | county results v1.0.0 | 2 | 2 | 0 | 44 |
| 2014 | IL | Heideman | county results v1.0.0 | 18 | 18 | 0 | 102 |
| 2014 | IN | Heideman | county results v1.0.0 | 8 | 9 | 0 | 82 |
| 2014 | IA | OpenElections | 20141104__ia__general__precinct.csv | 4 | 4 | 0 | 99 |
| 2014 | KS | Heideman | county results v1.0.0 | 4 | 4 | 0 | 105 |
| 2014 | KY | Heideman | county results v1.0.0 | 6 | 6 | 0 | 120 |
| 2014 | LA | Heideman | county results v1.0.0 | 4 | 6 | 3 | 40 |
| 2014 | ME | Heideman | county results v1.0.0 | 2 | 2 | 0 | 16 |
| 2014 | MD | Heideman | county results v1.0.0 | 8 | 8 | 0 | 24 |
| 2014 | MA | Heideman | county results v1.0.0 | 9 | 9 | 6 | 14 |
| 2014 | MI | Heideman | county results v1.0.0 | 14 | 14 | 0 | 83 |
| 2014 | MN | Heideman | county results v1.0.0 | 8 | 8 | 0 | 87 |
| 2014 | MS | Heideman | county results v1.0.0 | 4 | 4 | 1 | 82 |
| 2014 | MO | Heideman | county results v1.0.0 | 7 | 8 | 0 | 112 |
| 2014 | MT | Heideman | county results v1.0.0 | 1 | 1 | 0 | 56 |
| 2014 | NE | Heideman | county results v1.0.0 | 3 | 3 | 0 | 93 |
| 2014 | NV | Heideman | county results v1.0.0 | 4 | 4 | 0 | 17 |
| 2014 | NH | OpenElections | 20141104__nh__general__town.csv | 2 | 2 | 0 | 10 |
| 2014 | NJ | Heideman | county results v1.0.0 | 12 | 12 | 0 | 21 |
| 2014 | NM | Heideman | county results v1.0.0 | 3 | 3 | 0 | 33 |
| 2014 | NY | Heideman | county results v1.0.0 | 27 | 27 | 10 | 62 |
| 2014 | NC | Heideman | county results v1.0.0 | 12 | 13 | 1 | 100 |
| 2014 | ND | OpenElections | 20141104__nd__general__county.csv | 1 | 1 | 0 | 53 |
| 2014 | OH | Heideman | county results v1.0.0 | 16 | 16 | 1 | 88 |
| 2014 | OK | Heideman | county results v1.0.0 | 4 | 5 | 0 | 74 |
| 2014 | OR | Heideman | county results v1.0.0 | 5 | 5 | 0 | 36 |
| 2014 | PA | Heideman | county results v1.0.0 | 18 | 18 | 3 | 67 |
| 2014 | RI | Heideman | county results v1.0.0 | 2 | 2 | 0 | 5 |
| 2014 | SC | Heideman | county results v1.0.0 | 6 | 7 | 2 | 38 |
| 2014 | SD | OpenElections | 20141104__sd__general__county.csv | 1 | 1 | 0 | 66 |
| 2014 | TN | Heideman | county results v1.0.0 | 9 | 9 | 1 | 95 |
| 2014 | TX | Heideman | county results v1.0.0 | 36 | 36 | 13 | 253 |
| 2014 | UT | Heideman | county results v1.0.0 | 4 | 4 | 0 | 29 |
| 2014 | VT | Heideman | county results v1.0.0 | 1 | 1 | 0 | 14 |
| 2014 | VA | Heideman | county results v1.0.0 | 11 | 11 | 3 | 133 |
| 2014 | WA | Heideman | county results v1.0.0 | 10 | 10 | 1 | 39 |
| 2014 | WV | Heideman | county results v1.0.0 | 3 | 3 | 0 | 55 |
| 2014 | WI | Heideman | county results v1.0.0 | 8 | 8 | 0 | 72 |
| 2014 | WY | Heideman | county results v1.0.0 | 1 | 1 | 0 | 23 |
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
| 2018 | ME | MEDSL | precinct file | 2 | 2 | 0 | 16 |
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
| 2018 | NY | MEDSL | precinct file | 27 | 27 | 6 | 62 |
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
| 2022 | IN | MEDSL | precinct file | 9 | 9 | 0 | 91 |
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
