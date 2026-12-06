# Permit stretches by month

File `abh5-gwaq-normalized.csv`, extraction cutoff 2026-12-06.

Calendar days use end date minus start date. Source-business days are the publisher's duration field. Weekdays use (start, end] and supplied holidays. Unknown payment intervals remain blank.
Cohort month uses issuance for permits and filing-to-issuance, approval for Planning approval, and review start for review events. Unassigned includes open permits and missing anchors. Each source retains its own observation grain.
Percentiles use linear interpolation at (n - 1) × p. Shares use measured rows only. The OTC one-day goal applies to the median, and its share is contextual. Review share goals are 75%. The portal two-business-day goal applies to the median. A share within two days is contextual.
Excluded columns account for errors, source flags and missing required endpoints. Open reviews are excluded from duration shares and counted under missing. Threshold shares consequently differ from dashboards that include overdue open reviews.
Payment-removed requires fee due and paid dates contained in the measured interval. city_only additionally requires applicant response and resubmission dates, subtracting the union of both applicant intervals. These public datasets supply no payment pair.

| Source | Observation | Type | Family | Route | Month | Stretch | Endpoints | Days | Variant | Total | n | Error rows | Source flags | Missing | Median | p75 | p90 | Threshold | Within threshold % |
|---|---|---|---|---|---|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| abh5-gwaq | completeness_review | submission | building-submission |  | 2025-04 | completeness_letter | event_start_date -> event_end_date | calendar | inclusive | 189 | 189 | 0 | 0 | 0 | 14 | 16 | 19 | 21 | 98.41 |
| abh5-gwaq | completeness_review | submission | building-submission |  | 2025-05 | completeness_letter | event_start_date -> event_end_date | calendar | inclusive | 212 | 212 | 0 | 0 | 0 | 12 | 15 | 18 | 21 | 99.53 |
| abh5-gwaq | completeness_review | submission | building-submission |  | 2025-06 | completeness_letter | event_start_date -> event_end_date | calendar | inclusive | 175 | 175 | 0 | 0 | 0 | 12 | 15 | 18 | 21 | 99.43 |
| abh5-gwaq | completeness_review | submission | building-submission |  | 2025-07 | completeness_letter | event_start_date -> event_end_date | calendar | inclusive | 193 | 193 | 0 | 0 | 0 | 9 | 13 | 15 | 21 | 100 |
| abh5-gwaq | completeness_review | submission | building-submission |  | 2025-08 | completeness_letter | event_start_date -> event_end_date | calendar | inclusive | 173 | 173 | 0 | 0 | 0 | 12 | 15 | 20 | 21 | 99.42 |
| abh5-gwaq | completeness_review | submission | building-submission |  | 2025-09 | completeness_letter | event_start_date -> event_end_date | calendar | inclusive | 190 | 190 | 0 | 0 | 0 | 10 | 14 | 17 | 21 | 98.42 |
| abh5-gwaq | completeness_review | submission | building-submission |  | 2025-10 | completeness_letter | event_start_date -> event_end_date | calendar | inclusive | 191 | 191 | 0 | 0 | 0 | 12 | 16 | 20 | 21 | 97.38 |
| abh5-gwaq | completeness_review | submission | building-submission |  | 2025-11 | completeness_letter | event_start_date -> event_end_date | calendar | inclusive | 182 | 182 | 0 | 0 | 0 | 18 | 21 | 23 | 21 | 82.97 |
| abh5-gwaq | completeness_review | submission | building-submission |  | 2025-12 | completeness_letter | event_start_date -> event_end_date | calendar | inclusive | 294 | 294 | 0 | 0 | 0 | 18 | 21 | 22.7 | 21 | 77.89 |
| abh5-gwaq | completeness_review | submission | building-submission |  | 2026-01 | completeness_letter | event_start_date -> event_end_date | calendar | inclusive | 178 | 178 | 0 | 0 | 0 | 13 | 18 | 21 | 21 | 98.88 |
| abh5-gwaq | completeness_review | submission | building-submission |  | 2026-02 | completeness_letter | event_start_date -> event_end_date | calendar | inclusive | 189 | 189 | 0 | 0 | 0 | 13 | 18 | 21 | 21 | 97.88 |
| abh5-gwaq | completeness_review | submission | building-submission |  | 2026-03 | completeness_letter | event_start_date -> event_end_date | calendar | inclusive | 170 | 170 | 0 | 0 | 0 | 15 | 19 | 21 | 21 | 98.82 |
| abh5-gwaq | completeness_review | submission | building-submission |  | 2026-04 | completeness_letter | event_start_date -> event_end_date | calendar | inclusive | 189 | 189 | 0 | 0 | 0 | 13 | 18 | 21 | 21 | 99.47 |
| abh5-gwaq | completeness_review | submission | building-submission |  | 2026-05 | completeness_letter | event_start_date -> event_end_date | calendar | inclusive | 179 | 179 | 0 | 0 | 0 | 14 | 19 | 21 | 21 | 95.53 |
| abh5-gwaq | completeness_review | submission | building-submission |  | 2026-06 | completeness_letter | event_start_date -> event_end_date | calendar | inclusive | 226 | 226 | 0 | 0 | 0 | 18 | 21 | 21 | 21 | 91.15 |
| abh5-gwaq | completeness_review | submission | building-submission |  | 2026-07 | completeness_letter | event_start_date -> event_end_date | calendar | inclusive | 203 | 203 | 0 | 0 | 0 | 19 | 21 | 21 | 21 | 93.1 |
| abh5-gwaq | completeness_review | submission | building-submission |  | 2026-08 | completeness_letter | event_start_date -> event_end_date | calendar | inclusive | 241 | 241 | 0 | 0 | 0 | 17 | 19 | 21 | 21 | 97.1 |
| abh5-gwaq | completeness_review | submission | building-submission |  | 2026-09 | completeness_letter | event_start_date -> event_end_date | calendar | inclusive | 190 | 190 | 0 | 0 | 0 | 16 | 20 | 21 | 21 | 97.37 |
| abh5-gwaq | completeness_review | submission | building-submission |  | 2026-10 | completeness_letter | event_start_date -> event_end_date | calendar | inclusive | 169 | 169 | 0 | 0 | 0 | 16 | 19 | 21 | 21 | 97.04 |
| abh5-gwaq | completeness_review | submission | building-submission |  | 2026-11 | completeness_letter | event_start_date -> event_end_date | calendar | inclusive | 155 | 113 | 0 | 0 | 42 | 14 | 18 | 20 | 21 | 96.46 |
| abh5-gwaq | completeness_review | submission | building-submission |  | 2026-12 | completeness_letter | event_start_date -> event_end_date | calendar | inclusive | 27 | 2 | 0 | 0 | 25 | 1 | 1.5 | 1.8 | 21 | 100 |

Physical lines absent after structural parsing 0.
This report measures recorded intervals. Interpretation requires the source definitions and the metric definitions document.
