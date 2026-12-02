# midterms.csv build report

Built by `build_midterms.py` from MEDSL precinct returns for 2018, 2022.
Checked against official district totals: 2018 yes, 2022 NO.

## Problems to know about

- AK 2018: 282,166 votes have no county code and are left out
- AK-00 2018: MISSING from the precinct file (official D 131,199, R 149,779)
- AK 2018: 0 districts found, state has 1 seats (missing districts are often unopposed races that the state does not report)
- CA 2018: official totals are consistently 2.00x our precinct sums in every district, so the reference file looks wrong for this state; not checked
- CA-34 2018: CHECK, counted as uncontested but other candidates got 27%; make sure no major-party candidate is mislabelled (add it to CORRECTIONS if so)
- FL-10 2018: unopposed, not on the ballot, so no county results
- FL-14 2018: unopposed, not on the ballot, so no county results
- FL-21 2018: unopposed, not on the ballot, so no county results
- FL-24 2018: unopposed, not on the ballot, so no county results
- FL 2018: 23 districts found, state has 27 seats (missing districts are often unopposed races that the state does not report)
- IN 2018: 16 votes (write-ins and similar) have no district and are left out
- IN-03 2018: kept, but differs from official: D 82,754 vs official 86,610
- IN-08 2018: kept, but differs from official: D 84,099 vs official 86,895
- IN-09 2018: kept, but differs from official: R 146,879 vs official 153,271
- ME-02 2018: MISSING from the precinct file (official D 142,440, R 138,931)
- ME 2018: 1 districts found, state has 2 seats (missing districts are often unopposed races that the state does not report)
- MD-01 2018: kept, but differs from official: D 116,631 vs official 69,255; R 183,662 vs official 125,480
- MD-02 2018: kept, but differs from official: D 167,201 vs official 103,194; R 77,782 vs official 54,335
- MD-03 2018: kept, but differs from official: D 202,407 vs official 125,744; R 82,774 vs official 59,156
- MD-04 2018: kept, but differs from official: D 209,642 vs official 127,602; R 53,327 vs official 35,936
- MD-05 2018: kept, but differs from official: D 213,796 vs official 132,119; R 82,361 vs official 58,775
- MD-06 2018: kept, but differs from official: D 163,346 vs official 102,591; R 105,209 vs official 79,335
- MD-07 2018: kept, but differs from official: D 202,345 vs official 119,773; R 56,266 vs official 36,756
- MD-08 2018: kept, but differs from official: D 217,679 vs official 129,637; R 96,525 vs official 72,054
- MS-02 2018: CHECK, counted as uncontested but other candidates got 28%; make sure no major-party candidate is mislabelled (add it to CORRECTIONS if so)
- NJ-06 2018: kept, but differs from official: D 123,351 vs official 140,752; R 73,467 vs official 80,443
- NJ-08 2018: kept, but differs from official: D 123,539 vs official 119,881
- NJ-12 2018: kept, but differs from official: D 160,056 vs official 173,334; R 71,711 vs official 79,041
- NY 2018: 23 votes (write-ins and similar) have no district and are left out
- NY-04 2018: kept, but differs from official: R 97,117 vs official 100,571
- NY-18 2018: MISSING from the precinct file (official D 139,564, R 112,035)
- NY-20 2018: MISSING from the precinct file (official D 176,811, R 89,058)
- NY-21 2018: MISSING from the precinct file (official D 99,791, R 131,981)
- NY-22 2018: kept, but differs from official: D 133,485 vs official 127,715; R 132,830 vs official 123,242
- NY-25 2018: DROPPED, no D votes in the precinct file but 159,244 officially (would look uncontested)
- NY 2018: 23 districts found, state has 27 seats (missing districts are often unopposed races that the state does not report)
- OR-05 2018: kept, but differs from official: D 203,989 vs official 197,187; R 155,605 vs official 149,887
- RI 2018: 141 votes have no county code and are left out
- UT-01 2018: kept, but differs from official: D 65,574 vs official 63,308
- UT-03 2018: kept, but differs from official: D 68,456 vs official 70,686
- WA-02 2018: CHECK, counted as uncontested but other candidates got 29%; make sure no major-party candidate is mislabelled (add it to CORRECTIONS if so)
- all states 2022: no official district totals available, so districts were not checked (see REFERENCE_LOCAL in the script)
- AK 2022: 263,610 votes (write-ins and similar) have no district and are left out
- AK 2022: 0 districts found, state has 1 seats (missing districts are often unopposed races that the state does not report)
- AZ 2022: 2 votes (write-ins and similar) have no district and are left out
- FL-18 2022: CHECK, counted as uncontested but other candidates got 26%; make sure no major-party candidate is mislabelled (add it to CORRECTIONS if so)
- FL 2022: 27 districts found, state has 28 seats (missing districts are often unopposed races that the state does not report)
- GA 2022: 14 votes have no county code and are left out
- IN 2022: 8 districts found, state has 9 seats (missing districts are often unopposed races that the state does not report)
- LA 2022: 5 districts found, state has 6 seats (missing districts are often unopposed races that the state does not report)
- ND-AT-LARGE 2022: CHECK, counted as uncontested but other candidates got 38%; make sure no major-party candidate is mislabelled (add it to CORRECTIONS if so)
- RI 2022: 175 votes have no county code and are left out
- TX-26 2022: CHECK, counted as uncontested but other candidates got 31%; make sure no major-party candidate is mislabelled (add it to CORRECTIONS if so)
- WA 2022: 108 votes (write-ins and similar) have no district and are left out

## Per state

| Year | State | Districts found | Seats | Uncontested districts | Counties |
|---|---|---|---|---|---|
| 2018 | AL | 7 | 7 | 1 | 67 |
| 2018 | AK | 0 | 1 | 0 | 0 |
| 2018 | AZ | 9 | 9 | 1 | 15 |
| 2018 | AR | 4 | 4 | 0 | 75 |
| 2018 | CA | 53 | 53 | 9 | 58 |
| 2018 | CO | 7 | 7 | 0 | 64 |
| 2018 | CT | 5 | 5 | 0 | 8 |
| 2018 | DE | 1 | 1 | 0 | 3 |
| 2018 | FL | 23 | 27 | 1 | 67 |
| 2018 | GA | 14 | 14 | 2 | 159 |
| 2018 | HI | 2 | 2 | 0 | 4 |
| 2018 | ID | 2 | 2 | 0 | 44 |
| 2018 | IL | 18 | 18 | 0 | 102 |
| 2018 | IN | 9 | 9 | 0 | 91 |
| 2018 | IA | 4 | 4 | 0 | 99 |
| 2018 | KS | 4 | 4 | 0 | 105 |
| 2018 | KY | 6 | 6 | 0 | 120 |
| 2018 | LA | 6 | 6 | 1 | 64 |
| 2018 | ME | 1 | 2 | 0 | 6 |
| 2018 | MD | 8 | 8 | 0 | 24 |
| 2018 | MA | 9 | 9 | 4 | 14 |
| 2018 | MI | 14 | 14 | 1 | 83 |
| 2018 | MN | 8 | 8 | 0 | 87 |
| 2018 | MS | 4 | 4 | 1 | 82 |
| 2018 | MO | 8 | 8 | 0 | 115 |
| 2018 | MT | 1 | 1 | 0 | 56 |
| 2018 | NE | 3 | 3 | 0 | 93 |
| 2018 | NV | 4 | 4 | 0 | 17 |
| 2018 | NH | 2 | 2 | 0 | 10 |
| 2018 | NJ | 12 | 12 | 0 | 21 |
| 2018 | NM | 3 | 3 | 0 | 33 |
| 2018 | NY | 23 | 27 | 6 | 47 |
| 2018 | NC | 13 | 13 | 1 | 100 |
| 2018 | ND | 1 | 1 | 0 | 53 |
| 2018 | OH | 16 | 16 | 0 | 88 |
| 2018 | OK | 5 | 5 | 0 | 77 |
| 2018 | OR | 5 | 5 | 0 | 36 |
| 2018 | PA | 18 | 18 | 1 | 67 |
| 2018 | RI | 2 | 2 | 0 | 5 |
| 2018 | SC | 7 | 7 | 0 | 46 |
| 2018 | SD | 1 | 1 | 0 | 66 |
| 2018 | TN | 9 | 9 | 0 | 95 |
| 2018 | TX | 36 | 36 | 4 | 254 |
| 2018 | UT | 4 | 4 | 0 | 29 |
| 2018 | VT | 1 | 1 | 0 | 14 |
| 2018 | VA | 11 | 11 | 1 | 133 |
| 2018 | WA | 10 | 10 | 2 | 39 |
| 2018 | WV | 3 | 3 | 0 | 55 |
| 2018 | WI | 8 | 8 | 1 | 72 |
| 2018 | WY | 1 | 1 | 0 | 23 |
| 2022 | AL | 7 | 7 | 2 | 67 |
| 2022 | AK | 0 | 1 | 0 | 0 |
| 2022 | AZ | 9 | 9 | 2 | 15 |
| 2022 | AR | 4 | 4 | 0 | 74 |
| 2022 | CA | 52 | 52 | 7 | 58 |
| 2022 | CO | 8 | 8 | 0 | 64 |
| 2022 | CT | 5 | 5 | 0 | 8 |
| 2022 | DE | 1 | 1 | 0 | 3 |
| 2022 | FL | 27 | 28 | 2 | 67 |
| 2022 | GA | 14 | 14 | 0 | 159 |
| 2022 | HI | 2 | 2 | 0 | 4 |
| 2022 | ID | 2 | 2 | 0 | 43 |
| 2022 | IL | 17 | 17 | 1 | 102 |
| 2022 | IN | 8 | 9 | 0 | 38 |
| 2022 | IA | 4 | 4 | 0 | 99 |
| 2022 | KS | 4 | 4 | 0 | 105 |
| 2022 | KY | 6 | 6 | 0 | 120 |
| 2022 | LA | 5 | 6 | 1 | 49 |
| 2022 | ME | 2 | 2 | 0 | 16 |
| 2022 | MD | 8 | 8 | 0 | 24 |
| 2022 | MA | 9 | 9 | 1 | 14 |
| 2022 | MI | 13 | 13 | 0 | 83 |
| 2022 | MN | 8 | 8 | 0 | 87 |
| 2022 | MS | 4 | 4 | 0 | 82 |
| 2022 | MO | 8 | 8 | 0 | 115 |
| 2022 | MT | 2 | 2 | 0 | 56 |
| 2022 | NE | 3 | 3 | 0 | 93 |
| 2022 | NV | 4 | 4 | 0 | 17 |
| 2022 | NH | 2 | 2 | 0 | 10 |
| 2022 | NJ | 12 | 12 | 0 | 21 |
| 2022 | NM | 3 | 3 | 0 | 33 |
| 2022 | NY | 26 | 26 | 2 | 62 |
| 2022 | NC | 14 | 14 | 0 | 100 |
| 2022 | ND | 1 | 1 | 1 | 53 |
| 2022 | OH | 15 | 15 | 0 | 88 |
| 2022 | OK | 5 | 5 | 0 | 77 |
| 2022 | OR | 6 | 6 | 0 | 36 |
| 2022 | PA | 17 | 17 | 3 | 67 |
| 2022 | RI | 2 | 2 | 0 | 5 |
| 2022 | SC | 7 | 7 | 2 | 46 |
| 2022 | SD | 1 | 1 | 1 | 66 |
| 2022 | TN | 9 | 9 | 0 | 95 |
| 2022 | TX | 38 | 38 | 6 | 254 |
| 2022 | UT | 4 | 4 | 0 | 29 |
| 2022 | VT | 1 | 1 | 0 | 14 |
| 2022 | VA | 11 | 11 | 0 | 133 |
| 2022 | WA | 10 | 10 | 0 | 39 |
| 2022 | WV | 2 | 2 | 0 | 55 |
| 2022 | WI | 8 | 8 | 1 | 72 |
| 2022 | WY | 1 | 1 | 0 | 23 |
