# Permit stretches by month

File `d4jk-jw33-normalized.csv`, extraction cutoff 2026-12-06.

Calendar days use end date minus start date. Source-business days are the publisher's duration field. Weekdays use (start, end] and supplied holidays. Unknown payment intervals remain blank.
Cohort month uses issuance for permits and filing-to-issuance, approval for Planning approval, and review start for review events. Unassigned includes open permits and missing anchors. Each source retains its own observation grain.
Percentiles use linear interpolation at (n - 1) × p. Shares use measured rows only. The OTC one-day goal applies to the median, and its share is contextual. Review share goals are 75%. The portal two-business-day goal applies to the median. A share within two days is contextual.
Excluded columns account for errors, source flags and missing required endpoints. Open reviews are excluded from duration shares and counted under missing. Threshold shares consequently differ from dashboards that include overdue open reviews.
Payment-removed requires fee due and paid dates contained in the measured interval. city_only additionally requires applicant response and resubmission dates, subtracting the union of both applicant intervals. These public datasets supply no payment pair.

| Source | Observation | Type | Family | Route | Month | Stretch | Endpoints | Days | Variant | Total | n | Error rows | Source flags | Missing | Median | p75 | p90 | Threshold | Within threshold % |
|---|---|---|---|---|---|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| d4jk-jw33 | approval_review | planning-project | planning |  | 2025-04 | planning_approval | event_start_date -> event_end_date | calendar | inclusive | 72 | 72 | 0 | 0 | 0 | 143 | 234.25 | 643.1 |  |  |
| d4jk-jw33 | approval_review | planning-project | planning |  | 2025-05 | planning_approval | event_start_date -> event_end_date | calendar | inclusive | 74 | 73 | 1 | 0 | 0 | 112 | 263 | 793.2 |  |  |
| d4jk-jw33 | approval_review | planning-project | planning |  | 2025-06 | planning_approval | event_start_date -> event_end_date | calendar | inclusive | 64 | 63 | 1 | 0 | 0 | 105 | 228 | 479.2 |  |  |
| d4jk-jw33 | approval_review | planning-project | planning |  | 2025-07 | planning_approval | event_start_date -> event_end_date | calendar | inclusive | 72 | 72 | 0 | 0 | 0 | 115 | 283.75 | 948.7 |  |  |
| d4jk-jw33 | approval_review | planning-project | planning |  | 2025-08 | planning_approval | event_start_date -> event_end_date | calendar | inclusive | 54 | 54 | 0 | 0 | 0 | 148.5 | 296 | 535.1 |  |  |
| d4jk-jw33 | approval_review | planning-project | planning |  | 2025-09 | planning_approval | event_start_date -> event_end_date | calendar | inclusive | 68 | 68 | 0 | 0 | 0 | 103 | 186.25 | 353.6 |  |  |
| d4jk-jw33 | approval_review | planning-project | planning |  | 2025-10 | planning_approval | event_start_date -> event_end_date | calendar | inclusive | 73 | 73 | 0 | 0 | 0 | 117 | 203 | 583.6 |  |  |
| d4jk-jw33 | approval_review | planning-project | planning |  | 2025-11 | planning_approval | event_start_date -> event_end_date | calendar | inclusive | 73 | 73 | 0 | 0 | 0 | 105 | 169 | 326.6 |  |  |
| d4jk-jw33 | approval_review | planning-project | planning |  | 2025-12 | planning_approval | event_start_date -> event_end_date | calendar | inclusive | 79 | 79 | 0 | 0 | 0 | 119 | 234 | 575 |  |  |
| d4jk-jw33 | approval_review | planning-project | planning |  | 2026-01 | planning_approval | event_start_date -> event_end_date | calendar | inclusive | 42 | 42 | 0 | 0 | 0 | 150 | 264.5 | 349.6 |  |  |
| d4jk-jw33 | approval_review | planning-project | planning |  | 2026-02 | planning_approval | event_start_date -> event_end_date | calendar | inclusive | 59 | 59 | 0 | 0 | 0 | 107 | 225.5 | 555 |  |  |
| d4jk-jw33 | approval_review | planning-project | planning |  | 2026-03 | planning_approval | event_start_date -> event_end_date | calendar | inclusive | 53 | 53 | 0 | 0 | 0 | 162 | 328 | 566 |  |  |
| d4jk-jw33 | approval_review | planning-project | planning |  | 2026-04 | planning_approval | event_start_date -> event_end_date | calendar | inclusive | 66 | 66 | 0 | 0 | 0 | 174 | 378.25 | 1,077.5 |  |  |
| d4jk-jw33 | approval_review | planning-project | planning |  | 2026-05 | planning_approval | event_start_date -> event_end_date | calendar | inclusive | 57 | 57 | 0 | 0 | 0 | 89 | 188 | 483.2 |  |  |
| d4jk-jw33 | approval_review | planning-project | planning |  | 2026-06 | planning_approval | event_start_date -> event_end_date | calendar | inclusive | 58 | 58 | 0 | 0 | 0 | 85 | 152.75 | 247.9 |  |  |
| d4jk-jw33 | approval_review | planning-project | planning |  | 2026-07 | planning_approval | event_start_date -> event_end_date | calendar | inclusive | 52 | 52 | 0 | 0 | 0 | 119.5 | 223 | 771 |  |  |
| d4jk-jw33 | approval_review | planning-project | planning |  | 2026-08 | planning_approval | event_start_date -> event_end_date | calendar | inclusive | 52 | 52 | 0 | 0 | 0 | 121.5 | 282 | 521 |  |  |
| d4jk-jw33 | approval_review | planning-project | planning |  | 2026-09 | planning_approval | event_start_date -> event_end_date | calendar | inclusive | 47 | 47 | 0 | 0 | 0 | 115 | 199.5 | 315.8 |  |  |
| d4jk-jw33 | approval_review | planning-project | planning |  | 2026-10 | planning_approval | event_start_date -> event_end_date | calendar | inclusive | 56 | 56 | 0 | 0 | 0 | 108.5 | 220.25 | 477.5 |  |  |
| d4jk-jw33 | approval_review | planning-project | planning |  | 2026-11 | planning_approval | event_start_date -> event_end_date | calendar | inclusive | 49 | 49 | 0 | 0 | 0 | 96 | 143 | 253.2 |  |  |
| d4jk-jw33 | approval_review | planning-project | planning |  | 2026-12 | planning_approval | event_start_date -> event_end_date | calendar | inclusive | 14 | 14 | 0 | 0 | 0 | 153.5 | 213.25 | 634.6 |  |  |
| d4jk-jw33 | completeness_review | planning-project | planning |  | 2023-06 | completeness_letter | event_start_date -> event_end_date | calendar | inclusive | 1 | 1 | 0 | 0 | 0 | 12 | 12 | 12 | 21 | 100 |
| d4jk-jw33 | completeness_review | planning-project | planning |  | 2025-03 | completeness_letter | event_start_date -> event_end_date | calendar | inclusive | 2 | 2 | 0 | 0 | 0 | 5 | 6.5 | 7.4 | 21 | 100 |
| d4jk-jw33 | completeness_review | planning-project | planning |  | 2025-04 | completeness_letter | event_start_date -> event_end_date | calendar | inclusive | 67 | 67 | 0 | 0 | 0 | 16 | 22 | 29 | 21 | 65.67 |
| d4jk-jw33 | completeness_review | planning-project | planning |  | 2025-05 | completeness_letter | event_start_date -> event_end_date | calendar | inclusive | 76 | 76 | 0 | 0 | 0 | 18 | 25.25 | 27 | 21 | 60.53 |
| d4jk-jw33 | completeness_review | planning-project | planning |  | 2025-06 | completeness_letter | event_start_date -> event_end_date | calendar | inclusive | 97 | 89 | 8 | 0 | 0 | 15 | 20 | 21 | 21 | 96.63 |
| d4jk-jw33 | completeness_review | planning-project | planning |  | 2025-07 | completeness_letter | event_start_date -> event_end_date | calendar | inclusive | 50 | 49 | 0 | 1 | 0 | 14 | 18 | 21 | 21 | 97.96 |
| d4jk-jw33 | completeness_review | planning-project | planning |  | 2025-08 | completeness_letter | event_start_date -> event_end_date | calendar | inclusive | 79 | 79 | 0 | 0 | 0 | 9 | 14 | 18.4 | 21 | 97.47 |
| d4jk-jw33 | completeness_review | planning-project | planning |  | 2025-09 | completeness_letter | event_start_date -> event_end_date | calendar | inclusive | 79 | 77 | 2 | 0 | 0 | 12 | 15 | 19.4 | 21 | 100 |
| d4jk-jw33 | completeness_review | planning-project | planning |  | 2025-10 | completeness_letter | event_start_date -> event_end_date | calendar | inclusive | 74 | 73 | 1 | 0 | 0 | 13 | 18 | 21 | 21 | 100 |
| d4jk-jw33 | completeness_review | planning-project | planning |  | 2025-11 | completeness_letter | event_start_date -> event_end_date | calendar | inclusive | 50 | 49 | 0 | 0 | 1 | 16 | 19 | 21 | 21 | 95.92 |
| d4jk-jw33 | completeness_review | planning-project | planning |  | 2025-12 | completeness_letter | event_start_date -> event_end_date | calendar | inclusive | 75 | 73 | 0 | 1 | 1 | 19 | 21 | 21 | 21 | 90.41 |
| d4jk-jw33 | completeness_review | planning-project | planning |  | 2026-01 | completeness_letter | event_start_date -> event_end_date | calendar | inclusive | 66 | 66 | 0 | 0 | 0 | 13 | 16 | 20 | 21 | 100 |
| d4jk-jw33 | completeness_review | planning-project | planning |  | 2026-02 | completeness_letter | event_start_date -> event_end_date | calendar | inclusive | 63 | 61 | 0 | 1 | 1 | 15 | 19 | 21 | 21 | 98.36 |
| d4jk-jw33 | completeness_review | planning-project | planning |  | 2026-03 | completeness_letter | event_start_date -> event_end_date | calendar | inclusive | 74 | 73 | 0 | 1 | 0 | 15 | 20 | 21 | 21 | 97.26 |
| d4jk-jw33 | completeness_review | planning-project | planning |  | 2026-04 | completeness_letter | event_start_date -> event_end_date | calendar | inclusive | 66 | 66 | 0 | 0 | 0 | 15.5 | 19.75 | 21 | 21 | 98.48 |
| d4jk-jw33 | completeness_review | planning-project | planning |  | 2026-05 | completeness_letter | event_start_date -> event_end_date | calendar | inclusive | 63 | 60 | 0 | 2 | 1 | 16 | 21 | 21 | 21 | 95 |
| d4jk-jw33 | completeness_review | planning-project | planning |  | 2026-06 | completeness_letter | event_start_date -> event_end_date | calendar | inclusive | 69 | 69 | 0 | 0 | 0 | 16 | 20 | 21 | 21 | 92.75 |
| d4jk-jw33 | completeness_review | planning-project | planning |  | 2026-07 | completeness_letter | event_start_date -> event_end_date | calendar | inclusive | 69 | 66 | 1 | 1 | 1 | 16 | 20 | 21 | 21 | 100 |
| d4jk-jw33 | completeness_review | planning-project | planning |  | 2026-08 | completeness_letter | event_start_date -> event_end_date | calendar | inclusive | 54 | 54 | 0 | 0 | 0 | 12 | 19 | 21 | 21 | 100 |
| d4jk-jw33 | completeness_review | planning-project | planning |  | 2026-09 | completeness_letter | event_start_date -> event_end_date | calendar | inclusive | 51 | 50 | 0 | 0 | 1 | 15 | 21 | 21 | 21 | 98 |
| d4jk-jw33 | completeness_review | planning-project | planning |  | 2026-10 | completeness_letter | event_start_date -> event_end_date | calendar | inclusive | 76 | 75 | 0 | 0 | 1 | 17 | 21 | 21 | 21 | 98.67 |
| d4jk-jw33 | completeness_review | planning-project | planning |  | 2026-11 | completeness_letter | event_start_date -> event_end_date | calendar | inclusive | 71 | 40 | 4 | 0 | 27 | 11.5 | 20 | 21 | 21 | 100 |
| d4jk-jw33 | completeness_review | planning-project | planning |  | 2026-12 | completeness_letter | event_start_date -> event_end_date | calendar | inclusive | 13 | 0 | 0 | 0 | 13 |  |  |  | 21 |  |
| d4jk-jw33 | first_review | planning-project | planning |  | 2023-02 | first_comments | event_start_date -> event_end_date | calendar | inclusive | 1 | 1 | 0 | 0 | 0 | 104 | 104 | 104 | 30 | 0 |
| d4jk-jw33 | first_review | planning-project | planning |  | 2025-04 | first_comments | event_start_date -> event_end_date | calendar | inclusive | 8 | 6 | 0 | 0 | 2 | 28.5 | 29 | 29.5 | 30 | 100 |
| d4jk-jw33 | first_review | planning-project | planning |  | 2025-05 | first_comments | event_start_date -> event_end_date | calendar | inclusive | 28 | 24 | 0 | 0 | 4 | 25.5 | 29 | 35.1 | 30 | 83.33 |
| d4jk-jw33 | first_review | planning-project | planning |  | 2025-06 | first_comments | event_start_date -> event_end_date | calendar | inclusive | 61 | 52 | 1 | 0 | 8 | 27 | 29.25 | 34.6 | 30 | 86.54 |
| d4jk-jw33 | first_review | planning-project | planning |  | 2025-07 | first_comments | event_start_date -> event_end_date | calendar | inclusive | 45 | 40 | 0 | 0 | 5 | 27 | 29 | 34.2 | 30 | 87.5 |
| d4jk-jw33 | first_review | planning-project | planning |  | 2025-08 | first_comments | event_start_date -> event_end_date | calendar | inclusive | 51 | 45 | 0 | 0 | 6 | 29 | 30 | 36 | 30 | 82.22 |
| d4jk-jw33 | first_review | planning-project | planning |  | 2025-09 | first_comments | event_start_date -> event_end_date | calendar | inclusive | 51 | 48 | 0 | 0 | 3 | 28 | 30 | 37.5 | 30 | 81.25 |
| d4jk-jw33 | first_review | planning-project | planning |  | 2025-10 | first_comments | event_start_date -> event_end_date | calendar | inclusive | 48 | 41 | 0 | 0 | 7 | 26 | 29 | 48 | 30 | 85.37 |
| d4jk-jw33 | first_review | planning-project | planning |  | 2025-11 | first_comments | event_start_date -> event_end_date | calendar | inclusive | 44 | 39 | 0 | 0 | 5 | 27 | 29.5 | 37.8 | 30 | 84.62 |
| d4jk-jw33 | first_review | planning-project | planning |  | 2025-12 | first_comments | event_start_date -> event_end_date | calendar | inclusive | 43 | 39 | 0 | 0 | 4 | 29 | 30 | 41 | 30 | 76.92 |
| d4jk-jw33 | first_review | planning-project | planning |  | 2026-01 | first_comments | event_start_date -> event_end_date | calendar | inclusive | 51 | 47 | 0 | 0 | 4 | 28 | 30 | 33.4 | 30 | 87.23 |
| d4jk-jw33 | first_review | planning-project | planning |  | 2026-02 | first_comments | event_start_date -> event_end_date | calendar | inclusive | 50 | 45 | 0 | 0 | 5 | 27 | 30 | 30 | 30 | 91.11 |
| d4jk-jw33 | first_review | planning-project | planning |  | 2026-03 | first_comments | event_start_date -> event_end_date | calendar | inclusive | 60 | 53 | 0 | 0 | 7 | 27 | 29 | 30 | 30 | 92.45 |
| d4jk-jw33 | first_review | planning-project | planning |  | 2026-04 | first_comments | event_start_date -> event_end_date | calendar | inclusive | 60 | 52 | 0 | 0 | 8 | 27 | 30 | 30 | 30 | 92.31 |
| d4jk-jw33 | first_review | planning-project | planning |  | 2026-05 | first_comments | event_start_date -> event_end_date | calendar | inclusive | 55 | 51 | 0 | 0 | 4 | 28 | 30 | 34 | 30 | 84.31 |
| d4jk-jw33 | first_review | planning-project | planning |  | 2026-06 | first_comments | event_start_date -> event_end_date | calendar | inclusive | 66 | 56 | 0 | 0 | 10 | 29 | 30 | 35.5 | 30 | 87.5 |
| d4jk-jw33 | first_review | planning-project | planning |  | 2026-07 | first_comments | event_start_date -> event_end_date | calendar | inclusive | 59 | 49 | 0 | 0 | 10 | 26 | 29 | 30 | 30 | 93.88 |
| d4jk-jw33 | first_review | planning-project | planning |  | 2026-08 | first_comments | event_start_date -> event_end_date | calendar | inclusive | 60 | 52 | 0 | 0 | 8 | 28 | 30.25 | 39.7 | 30 | 75 |
| d4jk-jw33 | first_review | planning-project | planning |  | 2026-09 | first_comments | event_start_date -> event_end_date | calendar | inclusive | 61 | 50 | 0 | 0 | 11 | 28 | 29.75 | 35.5 | 30 | 82 |
| d4jk-jw33 | first_review | planning-project | planning |  | 2026-10 | first_comments | event_start_date -> event_end_date | calendar | inclusive | 41 | 33 | 0 | 0 | 8 | 29 | 31 | 36.6 | 30 | 69.7 |
| d4jk-jw33 | first_review | planning-project | planning |  | 2026-11 | first_comments | event_start_date -> event_end_date | calendar | inclusive | 63 | 14 | 0 | 0 | 49 | 23.5 | 28 | 29.7 | 30 | 100 |
| d4jk-jw33 | first_review | planning-project | planning |  | 2026-12 | first_comments | event_start_date -> event_end_date | calendar | inclusive | 10 | 0 | 0 | 0 | 10 |  |  |  | 30 |  |
| d4jk-jw33 | first_review | planning-project | planning |  | unassigned | first_comments | event_start_date -> event_end_date | calendar | inclusive | 179 | 0 | 179 | 0 | 0 |  |  |  | 30 |  |
| d4jk-jw33 | revision_review | planning-project | planning |  | 2023-01 | revision_response | event_start_date -> event_end_date | calendar | inclusive | 1 | 1 | 0 | 0 | 0 | 151 | 151 | 151 | 14 | 0 |
| d4jk-jw33 | revision_review | planning-project | planning |  | 2025-05 | revision_response | event_start_date -> event_end_date | calendar | inclusive | 2 | 2 | 0 | 0 | 0 | 6.5 | 6.75 | 6.9 | 14 | 100 |
| d4jk-jw33 | revision_review | planning-project | planning |  | 2025-06 | revision_response | event_start_date -> event_end_date | calendar | inclusive | 17 | 12 | 0 | 5 | 0 | 11 | 17.75 | 43.4 | 14 | 75 |
| d4jk-jw33 | revision_review | planning-project | planning |  | 2025-07 | revision_response | event_start_date -> event_end_date | calendar | inclusive | 29 | 26 | 2 | 1 | 0 | 7 | 14 | 23.5 | 14 | 76.92 |
| d4jk-jw33 | revision_review | planning-project | planning |  | 2025-08 | revision_response | event_start_date -> event_end_date | calendar | inclusive | 31 | 29 | 0 | 2 | 0 | 8 | 13 | 16.8 | 14 | 86.21 |
| d4jk-jw33 | revision_review | planning-project | planning |  | 2025-09 | revision_response | event_start_date -> event_end_date | calendar | inclusive | 44 | 37 | 1 | 6 | 0 | 13 | 14 | 26 | 14 | 78.38 |
| d4jk-jw33 | revision_review | planning-project | planning |  | 2025-10 | revision_response | event_start_date -> event_end_date | calendar | inclusive | 44 | 43 | 0 | 1 | 0 | 10 | 14 | 26.6 | 14 | 76.74 |
| d4jk-jw33 | revision_review | planning-project | planning |  | 2025-11 | revision_response | event_start_date -> event_end_date | calendar | inclusive | 40 | 40 | 0 | 0 | 0 | 10 | 13 | 20 | 14 | 82.5 |
| d4jk-jw33 | revision_review | planning-project | planning |  | 2025-12 | revision_response | event_start_date -> event_end_date | calendar | inclusive | 40 | 33 | 0 | 6 | 1 | 13 | 20 | 29.6 | 14 | 60.61 |
| d4jk-jw33 | revision_review | planning-project | planning |  | 2026-01 | revision_response | event_start_date -> event_end_date | calendar | inclusive | 37 | 33 | 1 | 3 | 0 | 12 | 14 | 31.8 | 14 | 78.79 |
| d4jk-jw33 | revision_review | planning-project | planning |  | 2026-02 | revision_response | event_start_date -> event_end_date | calendar | inclusive | 40 | 35 | 0 | 5 | 0 | 8 | 18.5 | 30.2 | 14 | 74.29 |
| d4jk-jw33 | revision_review | planning-project | planning |  | 2026-03 | revision_response | event_start_date -> event_end_date | calendar | inclusive | 63 | 59 | 0 | 4 | 0 | 13 | 16 | 29.4 | 14 | 66.1 |
| d4jk-jw33 | revision_review | planning-project | planning |  | 2026-04 | revision_response | event_start_date -> event_end_date | calendar | inclusive | 53 | 52 | 0 | 1 | 0 | 13.5 | 15 | 44.8 | 14 | 73.08 |
| d4jk-jw33 | revision_review | planning-project | planning |  | 2026-05 | revision_response | event_start_date -> event_end_date | calendar | inclusive | 66 | 62 | 1 | 1 | 2 | 13 | 21.25 | 34.9 | 14 | 64.52 |
| d4jk-jw33 | revision_review | planning-project | planning |  | 2026-06 | revision_response | event_start_date -> event_end_date | calendar | inclusive | 59 | 58 | 0 | 0 | 1 | 11 | 14 | 21 | 14 | 82.76 |
| d4jk-jw33 | revision_review | planning-project | planning |  | 2026-07 | revision_response | event_start_date -> event_end_date | calendar | inclusive | 73 | 67 | 0 | 6 | 0 | 11 | 14 | 26.8 | 14 | 76.12 |
| d4jk-jw33 | revision_review | planning-project | planning |  | 2026-08 | revision_response | event_start_date -> event_end_date | calendar | inclusive | 62 | 56 | 0 | 6 | 0 | 13 | 14.25 | 30 | 14 | 75 |
| d4jk-jw33 | revision_review | planning-project | planning |  | 2026-09 | revision_response | event_start_date -> event_end_date | calendar | inclusive | 60 | 49 | 0 | 8 | 3 | 12 | 20 | 33.2 | 14 | 69.39 |
| d4jk-jw33 | revision_review | planning-project | planning |  | 2026-10 | revision_response | event_start_date -> event_end_date | calendar | inclusive | 58 | 49 | 2 | 6 | 1 | 11 | 15 | 24 | 14 | 73.47 |
| d4jk-jw33 | revision_review | planning-project | planning |  | 2026-11 | revision_response | event_start_date -> event_end_date | calendar | inclusive | 53 | 37 | 1 | 2 | 13 | 10 | 14 | 17.2 | 14 | 86.49 |
| d4jk-jw33 | revision_review | planning-project | planning |  | 2026-12 | revision_response | event_start_date -> event_end_date | calendar | inclusive | 8 | 1 | 0 | 2 | 5 | 0 | 0 | 0 | 14 | 100 |
| d4jk-jw33 | revision_review | planning-project | planning |  | unassigned | revision_response | event_start_date -> event_end_date | calendar | inclusive | 3 | 0 | 3 | 0 | 0 |  |  |  | 14 |  |

Physical lines absent after structural parsing 0.
This report measures recorded intervals. Interpretation requires the source definitions and the metric definitions document.
