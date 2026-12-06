# Permit stretches by month

File `tyz3-vt28-normalized.csv`, extraction cutoff 2026-12-06.

Calendar days use end date minus start date. Source-business days are the publisher's duration field. Weekdays use (start, end] and supplied holidays. Unknown payment intervals remain blank.
Cohort month uses issuance for permits and filing-to-issuance, approval for Planning approval, and review start for review events. Unassigned includes open permits and missing anchors. Each source retains its own observation grain.
Percentiles use linear interpolation at (n - 1) × p. Shares use measured rows only. The OTC one-day goal applies to the median, and its share is contextual. Review share goals are 75%. The portal two-business-day goal applies to the median. A share within two days is contextual.
Excluded columns account for errors, source flags and missing required endpoints. Open reviews are excluded from duration shares and counted under missing. Threshold shares consequently differ from dashboards that include overdue open reviews.
Payment-removed requires fee due and paid dates contained in the measured interval. city_only additionally requires applicant response and resubmission dates, subtracting the union of both applicant intervals. These public datasets supply no payment pair.

| Source | Observation | Type | Family | Route | Month | Stretch | Endpoints | Days | Variant | Total | n | Error rows | Source flags | Missing | Median | p75 | p90 | Threshold | Within threshold % |
|---|---|---|---|---|---|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-02 | intake | submitted_date -> complete_date | calendar | inclusive | 85 | 0 | 0 | 0 | 85 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-02 | city_review | complete_date -> first_comment_date | calendar | inclusive | 85 | 0 | 0 | 0 | 85 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-02 | applicant_turn | first_comment_date -> resubmitted_date | calendar | inclusive | 85 | 0 | 0 | 0 | 85 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-02 | payment | fee_due_date -> paid_date | calendar | inclusive | 85 | 0 | 0 | 0 | 85 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-02 | issuance | paid_date -> issued_date | calendar | inclusive | 85 | 0 | 0 | 0 | 85 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-02 | total | submitted_date -> issued_date | calendar | inclusive | 85 | 85 | 0 | 0 | 0 | 2 | 3 | 7 |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-02 | total | submitted_date -> issued_date | calendar | payment-removed | 85 | 0 | 0 | 0 | 85 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-02 | city_only | submitted_date -> issued_date | calendar | inclusive | 85 | 0 | 0 | 0 | 85 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-03 | intake | submitted_date -> complete_date | calendar | inclusive | 199 | 0 | 0 | 0 | 199 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-03 | city_review | complete_date -> first_comment_date | calendar | inclusive | 199 | 0 | 0 | 0 | 199 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-03 | applicant_turn | first_comment_date -> resubmitted_date | calendar | inclusive | 199 | 0 | 0 | 0 | 199 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-03 | payment | fee_due_date -> paid_date | calendar | inclusive | 199 | 0 | 0 | 0 | 199 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-03 | issuance | paid_date -> issued_date | calendar | inclusive | 199 | 0 | 0 | 0 | 199 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-03 | total | submitted_date -> issued_date | calendar | inclusive | 199 | 199 | 0 | 0 | 0 | 2 | 5 | 7.2 |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-03 | total | submitted_date -> issued_date | calendar | payment-removed | 199 | 0 | 0 | 0 | 199 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-03 | city_only | submitted_date -> issued_date | calendar | inclusive | 199 | 0 | 0 | 0 | 199 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-04 | intake | submitted_date -> complete_date | calendar | inclusive | 178 | 0 | 0 | 0 | 178 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-04 | city_review | complete_date -> first_comment_date | calendar | inclusive | 178 | 0 | 0 | 0 | 178 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-04 | applicant_turn | first_comment_date -> resubmitted_date | calendar | inclusive | 178 | 0 | 0 | 0 | 178 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-04 | payment | fee_due_date -> paid_date | calendar | inclusive | 178 | 0 | 0 | 0 | 178 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-04 | issuance | paid_date -> issued_date | calendar | inclusive | 178 | 0 | 0 | 0 | 178 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-04 | total | submitted_date -> issued_date | calendar | inclusive | 178 | 178 | 0 | 0 | 0 | 2 | 7 | 14 |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-04 | total | submitted_date -> issued_date | calendar | payment-removed | 178 | 0 | 0 | 0 | 178 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-04 | city_only | submitted_date -> issued_date | calendar | inclusive | 178 | 0 | 0 | 0 | 178 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-05 | intake | submitted_date -> complete_date | calendar | inclusive | 200 | 0 | 0 | 0 | 200 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-05 | city_review | complete_date -> first_comment_date | calendar | inclusive | 200 | 0 | 0 | 0 | 200 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-05 | applicant_turn | first_comment_date -> resubmitted_date | calendar | inclusive | 200 | 0 | 0 | 0 | 200 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-05 | payment | fee_due_date -> paid_date | calendar | inclusive | 200 | 0 | 0 | 0 | 200 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-05 | issuance | paid_date -> issued_date | calendar | inclusive | 200 | 0 | 0 | 0 | 200 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-05 | total | submitted_date -> issued_date | calendar | inclusive | 200 | 200 | 0 | 0 | 0 | 3 | 6.25 | 12 |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-05 | total | submitted_date -> issued_date | calendar | payment-removed | 200 | 0 | 0 | 0 | 200 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-05 | city_only | submitted_date -> issued_date | calendar | inclusive | 200 | 0 | 0 | 0 | 200 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-06 | intake | submitted_date -> complete_date | calendar | inclusive | 216 | 0 | 0 | 0 | 216 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-06 | city_review | complete_date -> first_comment_date | calendar | inclusive | 216 | 0 | 0 | 0 | 216 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-06 | applicant_turn | first_comment_date -> resubmitted_date | calendar | inclusive | 216 | 0 | 0 | 0 | 216 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-06 | payment | fee_due_date -> paid_date | calendar | inclusive | 216 | 0 | 0 | 0 | 216 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-06 | issuance | paid_date -> issued_date | calendar | inclusive | 216 | 0 | 0 | 0 | 216 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-06 | total | submitted_date -> issued_date | calendar | inclusive | 216 | 216 | 0 | 0 | 0 | 6 | 13 | 29.5 |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-06 | total | submitted_date -> issued_date | calendar | payment-removed | 216 | 0 | 0 | 0 | 216 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-06 | city_only | submitted_date -> issued_date | calendar | inclusive | 216 | 0 | 0 | 0 | 216 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-07 | intake | submitted_date -> complete_date | calendar | inclusive | 210 | 0 | 0 | 0 | 210 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-07 | city_review | complete_date -> first_comment_date | calendar | inclusive | 210 | 0 | 0 | 0 | 210 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-07 | applicant_turn | first_comment_date -> resubmitted_date | calendar | inclusive | 210 | 0 | 0 | 0 | 210 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-07 | payment | fee_due_date -> paid_date | calendar | inclusive | 210 | 0 | 0 | 0 | 210 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-07 | issuance | paid_date -> issued_date | calendar | inclusive | 210 | 0 | 0 | 0 | 210 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-07 | total | submitted_date -> issued_date | calendar | inclusive | 210 | 210 | 0 | 0 | 0 | 4 | 8 | 22 |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-07 | total | submitted_date -> issued_date | calendar | payment-removed | 210 | 0 | 0 | 0 | 210 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-07 | city_only | submitted_date -> issued_date | calendar | inclusive | 210 | 0 | 0 | 0 | 210 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-08 | intake | submitted_date -> complete_date | calendar | inclusive | 213 | 0 | 0 | 0 | 213 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-08 | city_review | complete_date -> first_comment_date | calendar | inclusive | 213 | 0 | 0 | 0 | 213 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-08 | applicant_turn | first_comment_date -> resubmitted_date | calendar | inclusive | 213 | 0 | 0 | 0 | 213 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-08 | payment | fee_due_date -> paid_date | calendar | inclusive | 213 | 0 | 0 | 0 | 213 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-08 | issuance | paid_date -> issued_date | calendar | inclusive | 213 | 0 | 0 | 0 | 213 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-08 | total | submitted_date -> issued_date | calendar | inclusive | 213 | 213 | 0 | 0 | 0 | 5 | 10 | 28.8 |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-08 | total | submitted_date -> issued_date | calendar | payment-removed | 213 | 0 | 0 | 0 | 213 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-08 | city_only | submitted_date -> issued_date | calendar | inclusive | 213 | 0 | 0 | 0 | 213 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-09 | intake | submitted_date -> complete_date | calendar | inclusive | 196 | 0 | 0 | 0 | 196 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-09 | city_review | complete_date -> first_comment_date | calendar | inclusive | 196 | 0 | 0 | 0 | 196 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-09 | applicant_turn | first_comment_date -> resubmitted_date | calendar | inclusive | 196 | 0 | 0 | 0 | 196 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-09 | payment | fee_due_date -> paid_date | calendar | inclusive | 196 | 0 | 0 | 0 | 196 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-09 | issuance | paid_date -> issued_date | calendar | inclusive | 196 | 0 | 0 | 0 | 196 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-09 | total | submitted_date -> issued_date | calendar | inclusive | 196 | 196 | 0 | 0 | 0 | 6 | 10 | 20 |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-09 | total | submitted_date -> issued_date | calendar | payment-removed | 196 | 0 | 0 | 0 | 196 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-09 | city_only | submitted_date -> issued_date | calendar | inclusive | 196 | 0 | 0 | 0 | 196 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-10 | intake | submitted_date -> complete_date | calendar | inclusive | 265 | 0 | 0 | 0 | 265 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-10 | city_review | complete_date -> first_comment_date | calendar | inclusive | 265 | 0 | 0 | 0 | 265 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-10 | applicant_turn | first_comment_date -> resubmitted_date | calendar | inclusive | 265 | 0 | 0 | 0 | 265 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-10 | payment | fee_due_date -> paid_date | calendar | inclusive | 265 | 0 | 0 | 0 | 265 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-10 | issuance | paid_date -> issued_date | calendar | inclusive | 265 | 0 | 0 | 0 | 265 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-10 | total | submitted_date -> issued_date | calendar | inclusive | 265 | 265 | 0 | 0 | 0 | 5 | 10 | 25.2 |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-10 | total | submitted_date -> issued_date | calendar | payment-removed | 265 | 0 | 0 | 0 | 265 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-10 | city_only | submitted_date -> issued_date | calendar | inclusive | 265 | 0 | 0 | 0 | 265 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-11 | intake | submitted_date -> complete_date | calendar | inclusive | 203 | 0 | 0 | 0 | 203 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-11 | city_review | complete_date -> first_comment_date | calendar | inclusive | 203 | 0 | 0 | 0 | 203 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-11 | applicant_turn | first_comment_date -> resubmitted_date | calendar | inclusive | 203 | 0 | 0 | 0 | 203 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-11 | payment | fee_due_date -> paid_date | calendar | inclusive | 203 | 0 | 0 | 0 | 203 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-11 | issuance | paid_date -> issued_date | calendar | inclusive | 203 | 0 | 0 | 0 | 203 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-11 | total | submitted_date -> issued_date | calendar | inclusive | 203 | 203 | 0 | 0 | 0 | 3 | 7 | 17 |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-11 | total | submitted_date -> issued_date | calendar | payment-removed | 203 | 0 | 0 | 0 | 203 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-11 | city_only | submitted_date -> issued_date | calendar | inclusive | 203 | 0 | 0 | 0 | 203 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-12 | intake | submitted_date -> complete_date | calendar | inclusive | 30 | 0 | 0 | 0 | 30 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-12 | city_review | complete_date -> first_comment_date | calendar | inclusive | 30 | 0 | 0 | 0 | 30 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-12 | applicant_turn | first_comment_date -> resubmitted_date | calendar | inclusive | 30 | 0 | 0 | 0 | 30 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-12 | payment | fee_due_date -> paid_date | calendar | inclusive | 30 | 0 | 0 | 0 | 30 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-12 | issuance | paid_date -> issued_date | calendar | inclusive | 30 | 0 | 0 | 0 | 30 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-12 | total | submitted_date -> issued_date | calendar | inclusive | 30 | 30 | 0 | 0 | 0 | 1 | 9 | 17.8 |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-12 | total | submitted_date -> issued_date | calendar | payment-removed | 30 | 0 | 0 | 0 | 30 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-12 | city_only | submitted_date -> issued_date | calendar | inclusive | 30 | 0 | 0 | 0 | 30 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | unassigned | intake | submitted_date -> complete_date | calendar | inclusive | 374 | 0 | 0 | 0 | 374 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | unassigned | city_review | complete_date -> first_comment_date | calendar | inclusive | 374 | 0 | 0 | 0 | 374 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | unassigned | applicant_turn | first_comment_date -> resubmitted_date | calendar | inclusive | 374 | 0 | 0 | 0 | 374 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | unassigned | payment | fee_due_date -> paid_date | calendar | inclusive | 374 | 0 | 0 | 0 | 374 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | unassigned | issuance | paid_date -> issued_date | calendar | inclusive | 374 | 0 | 0 | 0 | 374 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | unassigned | total | submitted_date -> issued_date | calendar | inclusive | 374 | 0 | 0 | 0 | 374 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | unassigned | total | submitted_date -> issued_date | calendar | payment-removed | 374 | 0 | 0 | 0 | 374 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | unassigned | city_only | submitted_date -> issued_date | calendar | inclusive | 374 | 0 | 0 | 0 | 374 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-non-addressed | electrical-permit |  | 2026-09 | intake | submitted_date -> complete_date | calendar | inclusive | 2 | 0 | 0 | 0 | 2 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-non-addressed | electrical-permit |  | 2026-09 | city_review | complete_date -> first_comment_date | calendar | inclusive | 2 | 0 | 0 | 0 | 2 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-non-addressed | electrical-permit |  | 2026-09 | applicant_turn | first_comment_date -> resubmitted_date | calendar | inclusive | 2 | 0 | 0 | 0 | 2 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-non-addressed | electrical-permit |  | 2026-09 | payment | fee_due_date -> paid_date | calendar | inclusive | 2 | 0 | 0 | 0 | 2 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-non-addressed | electrical-permit |  | 2026-09 | issuance | paid_date -> issued_date | calendar | inclusive | 2 | 0 | 0 | 0 | 2 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-non-addressed | electrical-permit |  | 2026-09 | total | submitted_date -> issued_date | calendar | inclusive | 2 | 2 | 0 | 0 | 0 | 3 | 4.5 | 5.4 |  |  |
| tyz3-vt28 | permit | electrical-permit-non-addressed | electrical-permit |  | 2026-09 | total | submitted_date -> issued_date | calendar | payment-removed | 2 | 0 | 0 | 0 | 2 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-non-addressed | electrical-permit |  | 2026-09 | city_only | submitted_date -> issued_date | calendar | inclusive | 2 | 0 | 0 | 0 | 2 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-non-addressed | electrical-permit |  | 2026-10 | intake | submitted_date -> complete_date | calendar | inclusive | 1 | 0 | 0 | 0 | 1 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-non-addressed | electrical-permit |  | 2026-10 | city_review | complete_date -> first_comment_date | calendar | inclusive | 1 | 0 | 0 | 0 | 1 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-non-addressed | electrical-permit |  | 2026-10 | applicant_turn | first_comment_date -> resubmitted_date | calendar | inclusive | 1 | 0 | 0 | 0 | 1 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-non-addressed | electrical-permit |  | 2026-10 | payment | fee_due_date -> paid_date | calendar | inclusive | 1 | 0 | 0 | 0 | 1 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-non-addressed | electrical-permit |  | 2026-10 | issuance | paid_date -> issued_date | calendar | inclusive | 1 | 0 | 0 | 0 | 1 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-non-addressed | electrical-permit |  | 2026-10 | total | submitted_date -> issued_date | calendar | inclusive | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| tyz3-vt28 | permit | electrical-permit-non-addressed | electrical-permit |  | 2026-10 | total | submitted_date -> issued_date | calendar | payment-removed | 1 | 0 | 0 | 0 | 1 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-non-addressed | electrical-permit |  | 2026-10 | city_only | submitted_date -> issued_date | calendar | inclusive | 1 | 0 | 0 | 0 | 1 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-non-addressed | electrical-permit |  | 2026-11 | intake | submitted_date -> complete_date | calendar | inclusive | 1 | 0 | 0 | 0 | 1 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-non-addressed | electrical-permit |  | 2026-11 | city_review | complete_date -> first_comment_date | calendar | inclusive | 1 | 0 | 0 | 0 | 1 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-non-addressed | electrical-permit |  | 2026-11 | applicant_turn | first_comment_date -> resubmitted_date | calendar | inclusive | 1 | 0 | 0 | 0 | 1 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-non-addressed | electrical-permit |  | 2026-11 | payment | fee_due_date -> paid_date | calendar | inclusive | 1 | 0 | 0 | 0 | 1 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-non-addressed | electrical-permit |  | 2026-11 | issuance | paid_date -> issued_date | calendar | inclusive | 1 | 0 | 0 | 0 | 1 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-non-addressed | electrical-permit |  | 2026-11 | total | submitted_date -> issued_date | calendar | inclusive | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| tyz3-vt28 | permit | electrical-permit-non-addressed | electrical-permit |  | 2026-11 | total | submitted_date -> issued_date | calendar | payment-removed | 1 | 0 | 0 | 0 | 1 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-non-addressed | electrical-permit |  | 2026-11 | city_only | submitted_date -> issued_date | calendar | inclusive | 1 | 0 | 0 | 0 | 1 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-non-addressed | electrical-permit |  | unassigned | intake | submitted_date -> complete_date | calendar | inclusive | 4 | 0 | 0 | 0 | 4 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-non-addressed | electrical-permit |  | unassigned | city_review | complete_date -> first_comment_date | calendar | inclusive | 4 | 0 | 0 | 0 | 4 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-non-addressed | electrical-permit |  | unassigned | applicant_turn | first_comment_date -> resubmitted_date | calendar | inclusive | 4 | 0 | 0 | 0 | 4 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-non-addressed | electrical-permit |  | unassigned | payment | fee_due_date -> paid_date | calendar | inclusive | 4 | 0 | 0 | 0 | 4 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-non-addressed | electrical-permit |  | unassigned | issuance | paid_date -> issued_date | calendar | inclusive | 4 | 0 | 0 | 0 | 4 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-non-addressed | electrical-permit |  | unassigned | total | submitted_date -> issued_date | calendar | inclusive | 4 | 0 | 0 | 0 | 4 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-non-addressed | electrical-permit |  | unassigned | total | submitted_date -> issued_date | calendar | payment-removed | 4 | 0 | 0 | 0 | 4 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-non-addressed | electrical-permit |  | unassigned | city_only | submitted_date -> issued_date | calendar | inclusive | 4 | 0 | 0 | 0 | 4 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-standard | electrical-permit |  | 2026-07 | intake | submitted_date -> complete_date | calendar | inclusive | 2 | 0 | 0 | 0 | 2 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-standard | electrical-permit |  | 2026-07 | city_review | complete_date -> first_comment_date | calendar | inclusive | 2 | 0 | 0 | 0 | 2 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-standard | electrical-permit |  | 2026-07 | applicant_turn | first_comment_date -> resubmitted_date | calendar | inclusive | 2 | 0 | 0 | 0 | 2 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-standard | electrical-permit |  | 2026-07 | payment | fee_due_date -> paid_date | calendar | inclusive | 2 | 0 | 0 | 0 | 2 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-standard | electrical-permit |  | 2026-07 | issuance | paid_date -> issued_date | calendar | inclusive | 2 | 0 | 0 | 0 | 2 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-standard | electrical-permit |  | 2026-07 | total | submitted_date -> issued_date | calendar | inclusive | 2 | 2 | 0 | 0 | 0 | 3.5 | 5.25 | 6.3 |  |  |
| tyz3-vt28 | permit | electrical-permit-standard | electrical-permit |  | 2026-07 | total | submitted_date -> issued_date | calendar | payment-removed | 2 | 0 | 0 | 0 | 2 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-standard | electrical-permit |  | 2026-07 | city_only | submitted_date -> issued_date | calendar | inclusive | 2 | 0 | 0 | 0 | 2 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-standard | electrical-permit |  | 2026-08 | intake | submitted_date -> complete_date | calendar | inclusive | 4 | 0 | 0 | 0 | 4 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-standard | electrical-permit |  | 2026-08 | city_review | complete_date -> first_comment_date | calendar | inclusive | 4 | 0 | 0 | 0 | 4 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-standard | electrical-permit |  | 2026-08 | applicant_turn | first_comment_date -> resubmitted_date | calendar | inclusive | 4 | 0 | 0 | 0 | 4 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-standard | electrical-permit |  | 2026-08 | payment | fee_due_date -> paid_date | calendar | inclusive | 4 | 0 | 0 | 0 | 4 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-standard | electrical-permit |  | 2026-08 | issuance | paid_date -> issued_date | calendar | inclusive | 4 | 0 | 0 | 0 | 4 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-standard | electrical-permit |  | 2026-08 | total | submitted_date -> issued_date | calendar | inclusive | 4 | 4 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| tyz3-vt28 | permit | electrical-permit-standard | electrical-permit |  | 2026-08 | total | submitted_date -> issued_date | calendar | payment-removed | 4 | 0 | 0 | 0 | 4 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-standard | electrical-permit |  | 2026-08 | city_only | submitted_date -> issued_date | calendar | inclusive | 4 | 0 | 0 | 0 | 4 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-standard | electrical-permit |  | 2026-09 | intake | submitted_date -> complete_date | calendar | inclusive | 625 | 0 | 0 | 0 | 625 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-standard | electrical-permit |  | 2026-09 | city_review | complete_date -> first_comment_date | calendar | inclusive | 625 | 0 | 0 | 0 | 625 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-standard | electrical-permit |  | 2026-09 | applicant_turn | first_comment_date -> resubmitted_date | calendar | inclusive | 625 | 0 | 0 | 0 | 625 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-standard | electrical-permit |  | 2026-09 | payment | fee_due_date -> paid_date | calendar | inclusive | 625 | 0 | 0 | 0 | 625 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-standard | electrical-permit |  | 2026-09 | issuance | paid_date -> issued_date | calendar | inclusive | 625 | 0 | 0 | 0 | 625 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-standard | electrical-permit |  | 2026-09 | total | submitted_date -> issued_date | calendar | inclusive | 625 | 625 | 0 | 0 | 0 | 0 | 3 | 5 |  |  |
| tyz3-vt28 | permit | electrical-permit-standard | electrical-permit |  | 2026-09 | total | submitted_date -> issued_date | calendar | payment-removed | 625 | 0 | 0 | 0 | 625 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-standard | electrical-permit |  | 2026-09 | city_only | submitted_date -> issued_date | calendar | inclusive | 625 | 0 | 0 | 0 | 625 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-standard | electrical-permit |  | 2026-10 | intake | submitted_date -> complete_date | calendar | inclusive | 1313 | 0 | 0 | 0 | 1313 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-standard | electrical-permit |  | 2026-10 | city_review | complete_date -> first_comment_date | calendar | inclusive | 1313 | 0 | 0 | 0 | 1313 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-standard | electrical-permit |  | 2026-10 | applicant_turn | first_comment_date -> resubmitted_date | calendar | inclusive | 1313 | 0 | 0 | 0 | 1313 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-standard | electrical-permit |  | 2026-10 | payment | fee_due_date -> paid_date | calendar | inclusive | 1313 | 0 | 0 | 0 | 1313 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-standard | electrical-permit |  | 2026-10 | issuance | paid_date -> issued_date | calendar | inclusive | 1313 | 0 | 0 | 0 | 1313 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-standard | electrical-permit |  | 2026-10 | total | submitted_date -> issued_date | calendar | inclusive | 1313 | 1313 | 0 | 0 | 0 | 0 | 1 | 5 |  |  |
| tyz3-vt28 | permit | electrical-permit-standard | electrical-permit |  | 2026-10 | total | submitted_date -> issued_date | calendar | payment-removed | 1313 | 0 | 0 | 0 | 1313 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-standard | electrical-permit |  | 2026-10 | city_only | submitted_date -> issued_date | calendar | inclusive | 1313 | 0 | 0 | 0 | 1313 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-standard | electrical-permit |  | 2026-11 | intake | submitted_date -> complete_date | calendar | inclusive | 1014 | 0 | 0 | 0 | 1014 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-standard | electrical-permit |  | 2026-11 | city_review | complete_date -> first_comment_date | calendar | inclusive | 1014 | 0 | 0 | 0 | 1014 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-standard | electrical-permit |  | 2026-11 | applicant_turn | first_comment_date -> resubmitted_date | calendar | inclusive | 1014 | 0 | 0 | 0 | 1014 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-standard | electrical-permit |  | 2026-11 | payment | fee_due_date -> paid_date | calendar | inclusive | 1014 | 0 | 0 | 0 | 1014 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-standard | electrical-permit |  | 2026-11 | issuance | paid_date -> issued_date | calendar | inclusive | 1014 | 0 | 0 | 0 | 1014 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-standard | electrical-permit |  | 2026-11 | total | submitted_date -> issued_date | calendar | inclusive | 1014 | 1014 | 0 | 0 | 0 | 0 | 1 | 4.7 |  |  |
| tyz3-vt28 | permit | electrical-permit-standard | electrical-permit |  | 2026-11 | total | submitted_date -> issued_date | calendar | payment-removed | 1014 | 0 | 0 | 0 | 1014 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-standard | electrical-permit |  | 2026-11 | city_only | submitted_date -> issued_date | calendar | inclusive | 1014 | 0 | 0 | 0 | 1014 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-standard | electrical-permit |  | 2026-12 | intake | submitted_date -> complete_date | calendar | inclusive | 190 | 0 | 0 | 0 | 190 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-standard | electrical-permit |  | 2026-12 | city_review | complete_date -> first_comment_date | calendar | inclusive | 190 | 0 | 0 | 0 | 190 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-standard | electrical-permit |  | 2026-12 | applicant_turn | first_comment_date -> resubmitted_date | calendar | inclusive | 190 | 0 | 0 | 0 | 190 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-standard | electrical-permit |  | 2026-12 | payment | fee_due_date -> paid_date | calendar | inclusive | 190 | 0 | 0 | 0 | 190 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-standard | electrical-permit |  | 2026-12 | issuance | paid_date -> issued_date | calendar | inclusive | 190 | 0 | 0 | 0 | 190 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-standard | electrical-permit |  | 2026-12 | total | submitted_date -> issued_date | calendar | inclusive | 190 | 190 | 0 | 0 | 0 | 0 | 0 | 2.2 |  |  |
| tyz3-vt28 | permit | electrical-permit-standard | electrical-permit |  | 2026-12 | total | submitted_date -> issued_date | calendar | payment-removed | 190 | 0 | 0 | 0 | 190 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-standard | electrical-permit |  | 2026-12 | city_only | submitted_date -> issued_date | calendar | inclusive | 190 | 0 | 0 | 0 | 190 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-standard | electrical-permit |  | unassigned | intake | submitted_date -> complete_date | calendar | inclusive | 423 | 0 | 0 | 0 | 423 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-standard | electrical-permit |  | unassigned | city_review | complete_date -> first_comment_date | calendar | inclusive | 423 | 0 | 0 | 0 | 423 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-standard | electrical-permit |  | unassigned | applicant_turn | first_comment_date -> resubmitted_date | calendar | inclusive | 423 | 0 | 0 | 0 | 423 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-standard | electrical-permit |  | unassigned | payment | fee_due_date -> paid_date | calendar | inclusive | 423 | 0 | 0 | 0 | 423 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-standard | electrical-permit |  | unassigned | issuance | paid_date -> issued_date | calendar | inclusive | 423 | 0 | 0 | 0 | 423 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-standard | electrical-permit |  | unassigned | total | submitted_date -> issued_date | calendar | inclusive | 423 | 0 | 0 | 0 | 423 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-standard | electrical-permit |  | unassigned | total | submitted_date -> issued_date | calendar | payment-removed | 423 | 0 | 0 | 0 | 423 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-standard | electrical-permit |  | unassigned | city_only | submitted_date -> issued_date | calendar | inclusive | 423 | 0 | 0 | 0 | 423 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-02 | intake | submitted_date -> complete_date | calendar | inclusive | 20 | 0 | 0 | 0 | 20 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-02 | city_review | complete_date -> first_comment_date | calendar | inclusive | 20 | 0 | 0 | 0 | 20 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-02 | applicant_turn | first_comment_date -> resubmitted_date | calendar | inclusive | 20 | 0 | 0 | 0 | 20 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-02 | payment | fee_due_date -> paid_date | calendar | inclusive | 20 | 0 | 0 | 0 | 20 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-02 | issuance | paid_date -> issued_date | calendar | inclusive | 20 | 0 | 0 | 0 | 20 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-02 | total | submitted_date -> issued_date | calendar | inclusive | 20 | 20 | 0 | 0 | 0 | 4.5 | 5 | 10 |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-02 | total | submitted_date -> issued_date | calendar | payment-removed | 20 | 0 | 0 | 0 | 20 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-02 | city_only | submitted_date -> issued_date | calendar | inclusive | 20 | 0 | 0 | 0 | 20 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-03 | intake | submitted_date -> complete_date | calendar | inclusive | 116 | 0 | 0 | 0 | 116 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-03 | city_review | complete_date -> first_comment_date | calendar | inclusive | 116 | 0 | 0 | 0 | 116 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-03 | applicant_turn | first_comment_date -> resubmitted_date | calendar | inclusive | 116 | 0 | 0 | 0 | 116 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-03 | payment | fee_due_date -> paid_date | calendar | inclusive | 116 | 0 | 0 | 0 | 116 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-03 | issuance | paid_date -> issued_date | calendar | inclusive | 116 | 0 | 0 | 0 | 116 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-03 | total | submitted_date -> issued_date | calendar | inclusive | 116 | 116 | 0 | 0 | 0 | 7 | 13 | 21 |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-03 | total | submitted_date -> issued_date | calendar | payment-removed | 116 | 0 | 0 | 0 | 116 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-03 | city_only | submitted_date -> issued_date | calendar | inclusive | 116 | 0 | 0 | 0 | 116 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-04 | intake | submitted_date -> complete_date | calendar | inclusive | 124 | 0 | 0 | 0 | 124 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-04 | city_review | complete_date -> first_comment_date | calendar | inclusive | 124 | 0 | 0 | 0 | 124 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-04 | applicant_turn | first_comment_date -> resubmitted_date | calendar | inclusive | 124 | 0 | 0 | 0 | 124 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-04 | payment | fee_due_date -> paid_date | calendar | inclusive | 124 | 0 | 0 | 0 | 124 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-04 | issuance | paid_date -> issued_date | calendar | inclusive | 124 | 0 | 0 | 0 | 124 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-04 | total | submitted_date -> issued_date | calendar | inclusive | 124 | 124 | 0 | 0 | 0 | 9 | 18 | 39.9 |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-04 | total | submitted_date -> issued_date | calendar | payment-removed | 124 | 0 | 0 | 0 | 124 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-04 | city_only | submitted_date -> issued_date | calendar | inclusive | 124 | 0 | 0 | 0 | 124 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-05 | intake | submitted_date -> complete_date | calendar | inclusive | 103 | 0 | 0 | 0 | 103 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-05 | city_review | complete_date -> first_comment_date | calendar | inclusive | 103 | 0 | 0 | 0 | 103 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-05 | applicant_turn | first_comment_date -> resubmitted_date | calendar | inclusive | 103 | 0 | 0 | 0 | 103 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-05 | payment | fee_due_date -> paid_date | calendar | inclusive | 103 | 0 | 0 | 0 | 103 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-05 | issuance | paid_date -> issued_date | calendar | inclusive | 103 | 0 | 0 | 0 | 103 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-05 | total | submitted_date -> issued_date | calendar | inclusive | 103 | 103 | 0 | 0 | 0 | 8 | 15 | 29.8 |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-05 | total | submitted_date -> issued_date | calendar | payment-removed | 103 | 0 | 0 | 0 | 103 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-05 | city_only | submitted_date -> issued_date | calendar | inclusive | 103 | 0 | 0 | 0 | 103 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-06 | intake | submitted_date -> complete_date | calendar | inclusive | 162 | 0 | 0 | 0 | 162 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-06 | city_review | complete_date -> first_comment_date | calendar | inclusive | 162 | 0 | 0 | 0 | 162 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-06 | applicant_turn | first_comment_date -> resubmitted_date | calendar | inclusive | 162 | 0 | 0 | 0 | 162 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-06 | payment | fee_due_date -> paid_date | calendar | inclusive | 162 | 0 | 0 | 0 | 162 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-06 | issuance | paid_date -> issued_date | calendar | inclusive | 162 | 0 | 0 | 0 | 162 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-06 | total | submitted_date -> issued_date | calendar | inclusive | 162 | 162 | 0 | 0 | 0 | 15 | 32.75 | 63.5 |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-06 | total | submitted_date -> issued_date | calendar | payment-removed | 162 | 0 | 0 | 0 | 162 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-06 | city_only | submitted_date -> issued_date | calendar | inclusive | 162 | 0 | 0 | 0 | 162 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-07 | intake | submitted_date -> complete_date | calendar | inclusive | 161 | 0 | 0 | 0 | 161 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-07 | city_review | complete_date -> first_comment_date | calendar | inclusive | 161 | 0 | 0 | 0 | 161 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-07 | applicant_turn | first_comment_date -> resubmitted_date | calendar | inclusive | 161 | 0 | 0 | 0 | 161 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-07 | payment | fee_due_date -> paid_date | calendar | inclusive | 161 | 0 | 0 | 0 | 161 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-07 | issuance | paid_date -> issued_date | calendar | inclusive | 161 | 0 | 0 | 0 | 161 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-07 | total | submitted_date -> issued_date | calendar | inclusive | 161 | 161 | 0 | 0 | 0 | 12 | 23 | 55 |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-07 | total | submitted_date -> issued_date | calendar | payment-removed | 161 | 0 | 0 | 0 | 161 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-07 | city_only | submitted_date -> issued_date | calendar | inclusive | 161 | 0 | 0 | 0 | 161 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-08 | intake | submitted_date -> complete_date | calendar | inclusive | 140 | 0 | 0 | 0 | 140 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-08 | city_review | complete_date -> first_comment_date | calendar | inclusive | 140 | 0 | 0 | 0 | 140 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-08 | applicant_turn | first_comment_date -> resubmitted_date | calendar | inclusive | 140 | 0 | 0 | 0 | 140 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-08 | payment | fee_due_date -> paid_date | calendar | inclusive | 140 | 0 | 0 | 0 | 140 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-08 | issuance | paid_date -> issued_date | calendar | inclusive | 140 | 0 | 0 | 0 | 140 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-08 | total | submitted_date -> issued_date | calendar | inclusive | 140 | 140 | 0 | 0 | 0 | 5 | 21.25 | 63.1 |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-08 | total | submitted_date -> issued_date | calendar | payment-removed | 140 | 0 | 0 | 0 | 140 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-08 | city_only | submitted_date -> issued_date | calendar | inclusive | 140 | 0 | 0 | 0 | 140 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-09 | intake | submitted_date -> complete_date | calendar | inclusive | 113 | 0 | 0 | 0 | 113 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-09 | city_review | complete_date -> first_comment_date | calendar | inclusive | 113 | 0 | 0 | 0 | 113 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-09 | applicant_turn | first_comment_date -> resubmitted_date | calendar | inclusive | 113 | 0 | 0 | 0 | 113 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-09 | payment | fee_due_date -> paid_date | calendar | inclusive | 113 | 0 | 0 | 0 | 113 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-09 | issuance | paid_date -> issued_date | calendar | inclusive | 113 | 0 | 0 | 0 | 113 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-09 | total | submitted_date -> issued_date | calendar | inclusive | 113 | 113 | 0 | 0 | 0 | 14 | 30 | 74.8 |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-09 | total | submitted_date -> issued_date | calendar | payment-removed | 113 | 0 | 0 | 0 | 113 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-09 | city_only | submitted_date -> issued_date | calendar | inclusive | 113 | 0 | 0 | 0 | 113 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-10 | intake | submitted_date -> complete_date | calendar | inclusive | 158 | 0 | 0 | 0 | 158 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-10 | city_review | complete_date -> first_comment_date | calendar | inclusive | 158 | 0 | 0 | 0 | 158 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-10 | applicant_turn | first_comment_date -> resubmitted_date | calendar | inclusive | 158 | 0 | 0 | 0 | 158 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-10 | payment | fee_due_date -> paid_date | calendar | inclusive | 158 | 0 | 0 | 0 | 158 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-10 | issuance | paid_date -> issued_date | calendar | inclusive | 158 | 0 | 0 | 0 | 158 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-10 | total | submitted_date -> issued_date | calendar | inclusive | 158 | 158 | 0 | 0 | 0 | 13 | 26.5 | 58 |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-10 | total | submitted_date -> issued_date | calendar | payment-removed | 158 | 0 | 0 | 0 | 158 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-10 | city_only | submitted_date -> issued_date | calendar | inclusive | 158 | 0 | 0 | 0 | 158 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-11 | intake | submitted_date -> complete_date | calendar | inclusive | 129 | 0 | 0 | 0 | 129 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-11 | city_review | complete_date -> first_comment_date | calendar | inclusive | 129 | 0 | 0 | 0 | 129 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-11 | applicant_turn | first_comment_date -> resubmitted_date | calendar | inclusive | 129 | 0 | 0 | 0 | 129 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-11 | payment | fee_due_date -> paid_date | calendar | inclusive | 129 | 0 | 0 | 0 | 129 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-11 | issuance | paid_date -> issued_date | calendar | inclusive | 129 | 0 | 0 | 0 | 129 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-11 | total | submitted_date -> issued_date | calendar | inclusive | 129 | 129 | 0 | 0 | 0 | 12 | 24 | 47 |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-11 | total | submitted_date -> issued_date | calendar | payment-removed | 129 | 0 | 0 | 0 | 129 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-11 | city_only | submitted_date -> issued_date | calendar | inclusive | 129 | 0 | 0 | 0 | 129 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-12 | intake | submitted_date -> complete_date | calendar | inclusive | 17 | 0 | 0 | 0 | 17 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-12 | city_review | complete_date -> first_comment_date | calendar | inclusive | 17 | 0 | 0 | 0 | 17 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-12 | applicant_turn | first_comment_date -> resubmitted_date | calendar | inclusive | 17 | 0 | 0 | 0 | 17 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-12 | payment | fee_due_date -> paid_date | calendar | inclusive | 17 | 0 | 0 | 0 | 17 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-12 | issuance | paid_date -> issued_date | calendar | inclusive | 17 | 0 | 0 | 0 | 17 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-12 | total | submitted_date -> issued_date | calendar | inclusive | 17 | 17 | 0 | 0 | 0 | 22 | 41 | 88.6 |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-12 | total | submitted_date -> issued_date | calendar | payment-removed | 17 | 0 | 0 | 0 | 17 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-12 | city_only | submitted_date -> issued_date | calendar | inclusive | 17 | 0 | 0 | 0 | 17 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | unassigned | intake | submitted_date -> complete_date | calendar | inclusive | 275 | 0 | 0 | 0 | 275 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | unassigned | city_review | complete_date -> first_comment_date | calendar | inclusive | 275 | 0 | 0 | 0 | 275 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | unassigned | applicant_turn | first_comment_date -> resubmitted_date | calendar | inclusive | 275 | 0 | 0 | 0 | 275 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | unassigned | payment | fee_due_date -> paid_date | calendar | inclusive | 275 | 0 | 0 | 0 | 275 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | unassigned | issuance | paid_date -> issued_date | calendar | inclusive | 275 | 0 | 0 | 0 | 275 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | unassigned | total | submitted_date -> issued_date | calendar | inclusive | 275 | 0 | 0 | 0 | 275 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | unassigned | total | submitted_date -> issued_date | calendar | payment-removed | 275 | 0 | 0 | 0 | 275 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | unassigned | city_only | submitted_date -> issued_date | calendar | inclusive | 275 | 0 | 0 | 0 | 275 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-02 | intake | submitted_date -> complete_date | calendar | inclusive | 5 | 0 | 0 | 0 | 5 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-02 | city_review | complete_date -> first_comment_date | calendar | inclusive | 5 | 0 | 0 | 0 | 5 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-02 | applicant_turn | first_comment_date -> resubmitted_date | calendar | inclusive | 5 | 0 | 0 | 0 | 5 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-02 | payment | fee_due_date -> paid_date | calendar | inclusive | 5 | 0 | 0 | 0 | 5 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-02 | issuance | paid_date -> issued_date | calendar | inclusive | 5 | 0 | 0 | 0 | 5 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-02 | total | submitted_date -> issued_date | calendar | inclusive | 5 | 5 | 0 | 0 | 0 | 5 | 6 | 6.6 |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-02 | total | submitted_date -> issued_date | calendar | payment-removed | 5 | 0 | 0 | 0 | 5 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-02 | city_only | submitted_date -> issued_date | calendar | inclusive | 5 | 0 | 0 | 0 | 5 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-03 | intake | submitted_date -> complete_date | calendar | inclusive | 71 | 0 | 0 | 0 | 71 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-03 | city_review | complete_date -> first_comment_date | calendar | inclusive | 71 | 0 | 0 | 0 | 71 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-03 | applicant_turn | first_comment_date -> resubmitted_date | calendar | inclusive | 71 | 0 | 0 | 0 | 71 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-03 | payment | fee_due_date -> paid_date | calendar | inclusive | 71 | 0 | 0 | 0 | 71 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-03 | issuance | paid_date -> issued_date | calendar | inclusive | 71 | 0 | 0 | 0 | 71 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-03 | total | submitted_date -> issued_date | calendar | inclusive | 71 | 71 | 0 | 0 | 0 | 7 | 12 | 17 |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-03 | total | submitted_date -> issued_date | calendar | payment-removed | 71 | 0 | 0 | 0 | 71 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-03 | city_only | submitted_date -> issued_date | calendar | inclusive | 71 | 0 | 0 | 0 | 71 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-04 | intake | submitted_date -> complete_date | calendar | inclusive | 63 | 0 | 0 | 0 | 63 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-04 | city_review | complete_date -> first_comment_date | calendar | inclusive | 63 | 0 | 0 | 0 | 63 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-04 | applicant_turn | first_comment_date -> resubmitted_date | calendar | inclusive | 63 | 0 | 0 | 0 | 63 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-04 | payment | fee_due_date -> paid_date | calendar | inclusive | 63 | 0 | 0 | 0 | 63 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-04 | issuance | paid_date -> issued_date | calendar | inclusive | 63 | 0 | 0 | 0 | 63 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-04 | total | submitted_date -> issued_date | calendar | inclusive | 63 | 63 | 0 | 0 | 0 | 9 | 13 | 23.8 |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-04 | total | submitted_date -> issued_date | calendar | payment-removed | 63 | 0 | 0 | 0 | 63 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-04 | city_only | submitted_date -> issued_date | calendar | inclusive | 63 | 0 | 0 | 0 | 63 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-05 | intake | submitted_date -> complete_date | calendar | inclusive | 87 | 0 | 0 | 0 | 87 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-05 | city_review | complete_date -> first_comment_date | calendar | inclusive | 87 | 0 | 0 | 0 | 87 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-05 | applicant_turn | first_comment_date -> resubmitted_date | calendar | inclusive | 87 | 0 | 0 | 0 | 87 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-05 | payment | fee_due_date -> paid_date | calendar | inclusive | 87 | 0 | 0 | 0 | 87 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-05 | issuance | paid_date -> issued_date | calendar | inclusive | 87 | 0 | 0 | 0 | 87 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-05 | total | submitted_date -> issued_date | calendar | inclusive | 87 | 87 | 0 | 0 | 0 | 14 | 23 | 42 |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-05 | total | submitted_date -> issued_date | calendar | payment-removed | 87 | 0 | 0 | 0 | 87 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-05 | city_only | submitted_date -> issued_date | calendar | inclusive | 87 | 0 | 0 | 0 | 87 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-06 | intake | submitted_date -> complete_date | calendar | inclusive | 101 | 0 | 0 | 0 | 101 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-06 | city_review | complete_date -> first_comment_date | calendar | inclusive | 101 | 0 | 0 | 0 | 101 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-06 | applicant_turn | first_comment_date -> resubmitted_date | calendar | inclusive | 101 | 0 | 0 | 0 | 101 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-06 | payment | fee_due_date -> paid_date | calendar | inclusive | 101 | 0 | 0 | 0 | 101 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-06 | issuance | paid_date -> issued_date | calendar | inclusive | 101 | 0 | 0 | 0 | 101 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-06 | total | submitted_date -> issued_date | calendar | inclusive | 101 | 101 | 0 | 0 | 0 | 15 | 42 | 56 |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-06 | total | submitted_date -> issued_date | calendar | payment-removed | 101 | 0 | 0 | 0 | 101 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-06 | city_only | submitted_date -> issued_date | calendar | inclusive | 101 | 0 | 0 | 0 | 101 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-07 | intake | submitted_date -> complete_date | calendar | inclusive | 99 | 0 | 0 | 0 | 99 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-07 | city_review | complete_date -> first_comment_date | calendar | inclusive | 99 | 0 | 0 | 0 | 99 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-07 | applicant_turn | first_comment_date -> resubmitted_date | calendar | inclusive | 99 | 0 | 0 | 0 | 99 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-07 | payment | fee_due_date -> paid_date | calendar | inclusive | 99 | 0 | 0 | 0 | 99 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-07 | issuance | paid_date -> issued_date | calendar | inclusive | 99 | 0 | 0 | 0 | 99 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-07 | total | submitted_date -> issued_date | calendar | inclusive | 99 | 99 | 0 | 0 | 0 | 13 | 39.5 | 75 |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-07 | total | submitted_date -> issued_date | calendar | payment-removed | 99 | 0 | 0 | 0 | 99 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-07 | city_only | submitted_date -> issued_date | calendar | inclusive | 99 | 0 | 0 | 0 | 99 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-08 | intake | submitted_date -> complete_date | calendar | inclusive | 95 | 0 | 0 | 0 | 95 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-08 | city_review | complete_date -> first_comment_date | calendar | inclusive | 95 | 0 | 0 | 0 | 95 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-08 | applicant_turn | first_comment_date -> resubmitted_date | calendar | inclusive | 95 | 0 | 0 | 0 | 95 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-08 | payment | fee_due_date -> paid_date | calendar | inclusive | 95 | 0 | 0 | 0 | 95 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-08 | issuance | paid_date -> issued_date | calendar | inclusive | 95 | 0 | 0 | 0 | 95 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-08 | total | submitted_date -> issued_date | calendar | inclusive | 95 | 95 | 0 | 0 | 0 | 7 | 19.5 | 47 |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-08 | total | submitted_date -> issued_date | calendar | payment-removed | 95 | 0 | 0 | 0 | 95 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-08 | city_only | submitted_date -> issued_date | calendar | inclusive | 95 | 0 | 0 | 0 | 95 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-09 | intake | submitted_date -> complete_date | calendar | inclusive | 84 | 0 | 0 | 0 | 84 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-09 | city_review | complete_date -> first_comment_date | calendar | inclusive | 84 | 0 | 0 | 0 | 84 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-09 | applicant_turn | first_comment_date -> resubmitted_date | calendar | inclusive | 84 | 0 | 0 | 0 | 84 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-09 | payment | fee_due_date -> paid_date | calendar | inclusive | 84 | 0 | 0 | 0 | 84 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-09 | issuance | paid_date -> issued_date | calendar | inclusive | 84 | 0 | 0 | 0 | 84 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-09 | total | submitted_date -> issued_date | calendar | inclusive | 84 | 84 | 0 | 0 | 0 | 13 | 27.25 | 67.9 |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-09 | total | submitted_date -> issued_date | calendar | payment-removed | 84 | 0 | 0 | 0 | 84 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-09 | city_only | submitted_date -> issued_date | calendar | inclusive | 84 | 0 | 0 | 0 | 84 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-10 | intake | submitted_date -> complete_date | calendar | inclusive | 99 | 0 | 0 | 0 | 99 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-10 | city_review | complete_date -> first_comment_date | calendar | inclusive | 99 | 0 | 0 | 0 | 99 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-10 | applicant_turn | first_comment_date -> resubmitted_date | calendar | inclusive | 99 | 0 | 0 | 0 | 99 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-10 | payment | fee_due_date -> paid_date | calendar | inclusive | 99 | 0 | 0 | 0 | 99 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-10 | issuance | paid_date -> issued_date | calendar | inclusive | 99 | 0 | 0 | 0 | 99 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-10 | total | submitted_date -> issued_date | calendar | inclusive | 99 | 99 | 0 | 0 | 0 | 14 | 22.5 | 34.4 |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-10 | total | submitted_date -> issued_date | calendar | payment-removed | 99 | 0 | 0 | 0 | 99 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-10 | city_only | submitted_date -> issued_date | calendar | inclusive | 99 | 0 | 0 | 0 | 99 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-11 | intake | submitted_date -> complete_date | calendar | inclusive | 72 | 0 | 0 | 0 | 72 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-11 | city_review | complete_date -> first_comment_date | calendar | inclusive | 72 | 0 | 0 | 0 | 72 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-11 | applicant_turn | first_comment_date -> resubmitted_date | calendar | inclusive | 72 | 0 | 0 | 0 | 72 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-11 | payment | fee_due_date -> paid_date | calendar | inclusive | 72 | 0 | 0 | 0 | 72 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-11 | issuance | paid_date -> issued_date | calendar | inclusive | 72 | 0 | 0 | 0 | 72 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-11 | total | submitted_date -> issued_date | calendar | inclusive | 72 | 72 | 0 | 0 | 0 | 9.5 | 17 | 48 |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-11 | total | submitted_date -> issued_date | calendar | payment-removed | 72 | 0 | 0 | 0 | 72 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-11 | city_only | submitted_date -> issued_date | calendar | inclusive | 72 | 0 | 0 | 0 | 72 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-12 | intake | submitted_date -> complete_date | calendar | inclusive | 13 | 0 | 0 | 0 | 13 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-12 | city_review | complete_date -> first_comment_date | calendar | inclusive | 13 | 0 | 0 | 0 | 13 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-12 | applicant_turn | first_comment_date -> resubmitted_date | calendar | inclusive | 13 | 0 | 0 | 0 | 13 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-12 | payment | fee_due_date -> paid_date | calendar | inclusive | 13 | 0 | 0 | 0 | 13 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-12 | issuance | paid_date -> issued_date | calendar | inclusive | 13 | 0 | 0 | 0 | 13 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-12 | total | submitted_date -> issued_date | calendar | inclusive | 13 | 13 | 0 | 0 | 0 | 25 | 47 | 52.2 |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-12 | total | submitted_date -> issued_date | calendar | payment-removed | 13 | 0 | 0 | 0 | 13 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-12 | city_only | submitted_date -> issued_date | calendar | inclusive | 13 | 0 | 0 | 0 | 13 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | unassigned | intake | submitted_date -> complete_date | calendar | inclusive | 145 | 0 | 0 | 0 | 145 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | unassigned | city_review | complete_date -> first_comment_date | calendar | inclusive | 145 | 0 | 0 | 0 | 145 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | unassigned | applicant_turn | first_comment_date -> resubmitted_date | calendar | inclusive | 145 | 0 | 0 | 0 | 145 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | unassigned | payment | fee_due_date -> paid_date | calendar | inclusive | 145 | 0 | 0 | 0 | 145 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | unassigned | issuance | paid_date -> issued_date | calendar | inclusive | 145 | 0 | 0 | 0 | 145 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | unassigned | total | submitted_date -> issued_date | calendar | inclusive | 145 | 0 | 0 | 0 | 145 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | unassigned | total | submitted_date -> issued_date | calendar | payment-removed | 145 | 0 | 0 | 0 | 145 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | unassigned | city_only | submitted_date -> issued_date | calendar | inclusive | 145 | 0 | 0 | 0 | 145 |  |  |  |  |  |
| tyz3-vt28 | permit | kitchen-or-bath-remodeling-permit | building-permit |  | 2026-09 | intake | submitted_date -> complete_date | calendar | inclusive | 88 | 0 | 0 | 0 | 88 |  |  |  |  |  |
| tyz3-vt28 | permit | kitchen-or-bath-remodeling-permit | building-permit |  | 2026-09 | city_review | complete_date -> first_comment_date | calendar | inclusive | 88 | 0 | 0 | 0 | 88 |  |  |  |  |  |
| tyz3-vt28 | permit | kitchen-or-bath-remodeling-permit | building-permit |  | 2026-09 | applicant_turn | first_comment_date -> resubmitted_date | calendar | inclusive | 88 | 0 | 0 | 0 | 88 |  |  |  |  |  |
| tyz3-vt28 | permit | kitchen-or-bath-remodeling-permit | building-permit |  | 2026-09 | payment | fee_due_date -> paid_date | calendar | inclusive | 88 | 0 | 0 | 0 | 88 |  |  |  |  |  |
| tyz3-vt28 | permit | kitchen-or-bath-remodeling-permit | building-permit |  | 2026-09 | issuance | paid_date -> issued_date | calendar | inclusive | 88 | 0 | 0 | 0 | 88 |  |  |  |  |  |
| tyz3-vt28 | permit | kitchen-or-bath-remodeling-permit | building-permit |  | 2026-09 | total | submitted_date -> issued_date | calendar | inclusive | 88 | 88 | 0 | 0 | 0 | 2 | 5 | 7 |  |  |
| tyz3-vt28 | permit | kitchen-or-bath-remodeling-permit | building-permit |  | 2026-09 | total | submitted_date -> issued_date | calendar | payment-removed | 88 | 0 | 0 | 0 | 88 |  |  |  |  |  |
| tyz3-vt28 | permit | kitchen-or-bath-remodeling-permit | building-permit |  | 2026-09 | city_only | submitted_date -> issued_date | calendar | inclusive | 88 | 0 | 0 | 0 | 88 |  |  |  |  |  |
| tyz3-vt28 | permit | kitchen-or-bath-remodeling-permit | building-permit |  | 2026-10 | intake | submitted_date -> complete_date | calendar | inclusive | 166 | 0 | 0 | 0 | 166 |  |  |  |  |  |
| tyz3-vt28 | permit | kitchen-or-bath-remodeling-permit | building-permit |  | 2026-10 | city_review | complete_date -> first_comment_date | calendar | inclusive | 166 | 0 | 0 | 0 | 166 |  |  |  |  |  |
| tyz3-vt28 | permit | kitchen-or-bath-remodeling-permit | building-permit |  | 2026-10 | applicant_turn | first_comment_date -> resubmitted_date | calendar | inclusive | 166 | 0 | 0 | 0 | 166 |  |  |  |  |  |
| tyz3-vt28 | permit | kitchen-or-bath-remodeling-permit | building-permit |  | 2026-10 | payment | fee_due_date -> paid_date | calendar | inclusive | 166 | 0 | 0 | 0 | 166 |  |  |  |  |  |
| tyz3-vt28 | permit | kitchen-or-bath-remodeling-permit | building-permit |  | 2026-10 | issuance | paid_date -> issued_date | calendar | inclusive | 166 | 0 | 0 | 0 | 166 |  |  |  |  |  |
| tyz3-vt28 | permit | kitchen-or-bath-remodeling-permit | building-permit |  | 2026-10 | total | submitted_date -> issued_date | calendar | inclusive | 166 | 166 | 0 | 0 | 0 | 1 | 3 | 7 |  |  |
| tyz3-vt28 | permit | kitchen-or-bath-remodeling-permit | building-permit |  | 2026-10 | total | submitted_date -> issued_date | calendar | payment-removed | 166 | 0 | 0 | 0 | 166 |  |  |  |  |  |
| tyz3-vt28 | permit | kitchen-or-bath-remodeling-permit | building-permit |  | 2026-10 | city_only | submitted_date -> issued_date | calendar | inclusive | 166 | 0 | 0 | 0 | 166 |  |  |  |  |  |
| tyz3-vt28 | permit | kitchen-or-bath-remodeling-permit | building-permit |  | 2026-11 | intake | submitted_date -> complete_date | calendar | inclusive | 136 | 0 | 0 | 0 | 136 |  |  |  |  |  |
| tyz3-vt28 | permit | kitchen-or-bath-remodeling-permit | building-permit |  | 2026-11 | city_review | complete_date -> first_comment_date | calendar | inclusive | 136 | 0 | 0 | 0 | 136 |  |  |  |  |  |
| tyz3-vt28 | permit | kitchen-or-bath-remodeling-permit | building-permit |  | 2026-11 | applicant_turn | first_comment_date -> resubmitted_date | calendar | inclusive | 136 | 0 | 0 | 0 | 136 |  |  |  |  |  |
| tyz3-vt28 | permit | kitchen-or-bath-remodeling-permit | building-permit |  | 2026-11 | payment | fee_due_date -> paid_date | calendar | inclusive | 136 | 0 | 0 | 0 | 136 |  |  |  |  |  |
| tyz3-vt28 | permit | kitchen-or-bath-remodeling-permit | building-permit |  | 2026-11 | issuance | paid_date -> issued_date | calendar | inclusive | 136 | 0 | 0 | 0 | 136 |  |  |  |  |  |
| tyz3-vt28 | permit | kitchen-or-bath-remodeling-permit | building-permit |  | 2026-11 | total | submitted_date -> issued_date | calendar | inclusive | 136 | 136 | 0 | 0 | 0 | 0 | 3.25 | 11 |  |  |
| tyz3-vt28 | permit | kitchen-or-bath-remodeling-permit | building-permit |  | 2026-11 | total | submitted_date -> issued_date | calendar | payment-removed | 136 | 0 | 0 | 0 | 136 |  |  |  |  |  |
| tyz3-vt28 | permit | kitchen-or-bath-remodeling-permit | building-permit |  | 2026-11 | city_only | submitted_date -> issued_date | calendar | inclusive | 136 | 0 | 0 | 0 | 136 |  |  |  |  |  |
| tyz3-vt28 | permit | kitchen-or-bath-remodeling-permit | building-permit |  | 2026-12 | intake | submitted_date -> complete_date | calendar | inclusive | 25 | 0 | 0 | 0 | 25 |  |  |  |  |  |
| tyz3-vt28 | permit | kitchen-or-bath-remodeling-permit | building-permit |  | 2026-12 | city_review | complete_date -> first_comment_date | calendar | inclusive | 25 | 0 | 0 | 0 | 25 |  |  |  |  |  |
| tyz3-vt28 | permit | kitchen-or-bath-remodeling-permit | building-permit |  | 2026-12 | applicant_turn | first_comment_date -> resubmitted_date | calendar | inclusive | 25 | 0 | 0 | 0 | 25 |  |  |  |  |  |
| tyz3-vt28 | permit | kitchen-or-bath-remodeling-permit | building-permit |  | 2026-12 | payment | fee_due_date -> paid_date | calendar | inclusive | 25 | 0 | 0 | 0 | 25 |  |  |  |  |  |
| tyz3-vt28 | permit | kitchen-or-bath-remodeling-permit | building-permit |  | 2026-12 | issuance | paid_date -> issued_date | calendar | inclusive | 25 | 0 | 0 | 0 | 25 |  |  |  |  |  |
| tyz3-vt28 | permit | kitchen-or-bath-remodeling-permit | building-permit |  | 2026-12 | total | submitted_date -> issued_date | calendar | inclusive | 25 | 25 | 0 | 0 | 0 | 0 | 1 | 1 |  |  |
| tyz3-vt28 | permit | kitchen-or-bath-remodeling-permit | building-permit |  | 2026-12 | total | submitted_date -> issued_date | calendar | payment-removed | 25 | 0 | 0 | 0 | 25 |  |  |  |  |  |
| tyz3-vt28 | permit | kitchen-or-bath-remodeling-permit | building-permit |  | 2026-12 | city_only | submitted_date -> issued_date | calendar | inclusive | 25 | 0 | 0 | 0 | 25 |  |  |  |  |  |
| tyz3-vt28 | permit | kitchen-or-bath-remodeling-permit | building-permit |  | unassigned | intake | submitted_date -> complete_date | calendar | inclusive | 99 | 0 | 0 | 0 | 99 |  |  |  |  |  |
| tyz3-vt28 | permit | kitchen-or-bath-remodeling-permit | building-permit |  | unassigned | city_review | complete_date -> first_comment_date | calendar | inclusive | 99 | 0 | 0 | 0 | 99 |  |  |  |  |  |
| tyz3-vt28 | permit | kitchen-or-bath-remodeling-permit | building-permit |  | unassigned | applicant_turn | first_comment_date -> resubmitted_date | calendar | inclusive | 99 | 0 | 0 | 0 | 99 |  |  |  |  |  |
| tyz3-vt28 | permit | kitchen-or-bath-remodeling-permit | building-permit |  | unassigned | payment | fee_due_date -> paid_date | calendar | inclusive | 99 | 0 | 0 | 0 | 99 |  |  |  |  |  |
| tyz3-vt28 | permit | kitchen-or-bath-remodeling-permit | building-permit |  | unassigned | issuance | paid_date -> issued_date | calendar | inclusive | 99 | 0 | 0 | 0 | 99 |  |  |  |  |  |
| tyz3-vt28 | permit | kitchen-or-bath-remodeling-permit | building-permit |  | unassigned | total | submitted_date -> issued_date | calendar | inclusive | 99 | 0 | 0 | 0 | 99 |  |  |  |  |  |
| tyz3-vt28 | permit | kitchen-or-bath-remodeling-permit | building-permit |  | unassigned | total | submitted_date -> issued_date | calendar | payment-removed | 99 | 0 | 0 | 0 | 99 |  |  |  |  |  |
| tyz3-vt28 | permit | kitchen-or-bath-remodeling-permit | building-permit |  | unassigned | city_only | submitted_date -> issued_date | calendar | inclusive | 99 | 0 | 0 | 0 | 99 |  |  |  |  |  |
| tyz3-vt28 | permit | plumbing-and-mechanical-permit | plumbing-permit |  | 2026-08 | intake | submitted_date -> complete_date | calendar | inclusive | 6 | 0 | 0 | 0 | 6 |  |  |  |  |  |
| tyz3-vt28 | permit | plumbing-and-mechanical-permit | plumbing-permit |  | 2026-08 | city_review | complete_date -> first_comment_date | calendar | inclusive | 6 | 0 | 0 | 0 | 6 |  |  |  |  |  |
| tyz3-vt28 | permit | plumbing-and-mechanical-permit | plumbing-permit |  | 2026-08 | applicant_turn | first_comment_date -> resubmitted_date | calendar | inclusive | 6 | 0 | 0 | 0 | 6 |  |  |  |  |  |
| tyz3-vt28 | permit | plumbing-and-mechanical-permit | plumbing-permit |  | 2026-08 | payment | fee_due_date -> paid_date | calendar | inclusive | 6 | 0 | 0 | 0 | 6 |  |  |  |  |  |
| tyz3-vt28 | permit | plumbing-and-mechanical-permit | plumbing-permit |  | 2026-08 | issuance | paid_date -> issued_date | calendar | inclusive | 6 | 0 | 0 | 0 | 6 |  |  |  |  |  |
| tyz3-vt28 | permit | plumbing-and-mechanical-permit | plumbing-permit |  | 2026-08 | total | submitted_date -> issued_date | calendar | inclusive | 6 | 6 | 0 | 0 | 0 | 0 | 3.75 | 19.5 |  |  |
| tyz3-vt28 | permit | plumbing-and-mechanical-permit | plumbing-permit |  | 2026-08 | total | submitted_date -> issued_date | calendar | payment-removed | 6 | 0 | 0 | 0 | 6 |  |  |  |  |  |
| tyz3-vt28 | permit | plumbing-and-mechanical-permit | plumbing-permit |  | 2026-08 | city_only | submitted_date -> issued_date | calendar | inclusive | 6 | 0 | 0 | 0 | 6 |  |  |  |  |  |
| tyz3-vt28 | permit | plumbing-and-mechanical-permit | plumbing-permit |  | 2026-09 | intake | submitted_date -> complete_date | calendar | inclusive | 634 | 0 | 0 | 0 | 634 |  |  |  |  |  |
| tyz3-vt28 | permit | plumbing-and-mechanical-permit | plumbing-permit |  | 2026-09 | city_review | complete_date -> first_comment_date | calendar | inclusive | 634 | 0 | 0 | 0 | 634 |  |  |  |  |  |
| tyz3-vt28 | permit | plumbing-and-mechanical-permit | plumbing-permit |  | 2026-09 | applicant_turn | first_comment_date -> resubmitted_date | calendar | inclusive | 634 | 0 | 0 | 0 | 634 |  |  |  |  |  |
| tyz3-vt28 | permit | plumbing-and-mechanical-permit | plumbing-permit |  | 2026-09 | payment | fee_due_date -> paid_date | calendar | inclusive | 634 | 0 | 0 | 0 | 634 |  |  |  |  |  |
| tyz3-vt28 | permit | plumbing-and-mechanical-permit | plumbing-permit |  | 2026-09 | issuance | paid_date -> issued_date | calendar | inclusive | 634 | 0 | 0 | 0 | 634 |  |  |  |  |  |
| tyz3-vt28 | permit | plumbing-and-mechanical-permit | plumbing-permit |  | 2026-09 | total | submitted_date -> issued_date | calendar | inclusive | 634 | 634 | 0 | 0 | 0 | 0 | 4 | 6 |  |  |
| tyz3-vt28 | permit | plumbing-and-mechanical-permit | plumbing-permit |  | 2026-09 | total | submitted_date -> issued_date | calendar | payment-removed | 634 | 0 | 0 | 0 | 634 |  |  |  |  |  |
| tyz3-vt28 | permit | plumbing-and-mechanical-permit | plumbing-permit |  | 2026-09 | city_only | submitted_date -> issued_date | calendar | inclusive | 634 | 0 | 0 | 0 | 634 |  |  |  |  |  |
| tyz3-vt28 | permit | plumbing-and-mechanical-permit | plumbing-permit |  | 2026-10 | intake | submitted_date -> complete_date | calendar | inclusive | 1351 | 0 | 0 | 0 | 1351 |  |  |  |  |  |
| tyz3-vt28 | permit | plumbing-and-mechanical-permit | plumbing-permit |  | 2026-10 | city_review | complete_date -> first_comment_date | calendar | inclusive | 1351 | 0 | 0 | 0 | 1351 |  |  |  |  |  |
| tyz3-vt28 | permit | plumbing-and-mechanical-permit | plumbing-permit |  | 2026-10 | applicant_turn | first_comment_date -> resubmitted_date | calendar | inclusive | 1351 | 0 | 0 | 0 | 1351 |  |  |  |  |  |
| tyz3-vt28 | permit | plumbing-and-mechanical-permit | plumbing-permit |  | 2026-10 | payment | fee_due_date -> paid_date | calendar | inclusive | 1351 | 0 | 0 | 0 | 1351 |  |  |  |  |  |
| tyz3-vt28 | permit | plumbing-and-mechanical-permit | plumbing-permit |  | 2026-10 | issuance | paid_date -> issued_date | calendar | inclusive | 1351 | 0 | 0 | 0 | 1351 |  |  |  |  |  |
| tyz3-vt28 | permit | plumbing-and-mechanical-permit | plumbing-permit |  | 2026-10 | total | submitted_date -> issued_date | calendar | inclusive | 1351 | 1351 | 0 | 0 | 0 | 0 | 1 | 5 |  |  |
| tyz3-vt28 | permit | plumbing-and-mechanical-permit | plumbing-permit |  | 2026-10 | total | submitted_date -> issued_date | calendar | payment-removed | 1351 | 0 | 0 | 0 | 1351 |  |  |  |  |  |
| tyz3-vt28 | permit | plumbing-and-mechanical-permit | plumbing-permit |  | 2026-10 | city_only | submitted_date -> issued_date | calendar | inclusive | 1351 | 0 | 0 | 0 | 1351 |  |  |  |  |  |
| tyz3-vt28 | permit | plumbing-and-mechanical-permit | plumbing-permit |  | 2026-11 | intake | submitted_date -> complete_date | calendar | inclusive | 1067 | 0 | 0 | 0 | 1067 |  |  |  |  |  |
| tyz3-vt28 | permit | plumbing-and-mechanical-permit | plumbing-permit |  | 2026-11 | city_review | complete_date -> first_comment_date | calendar | inclusive | 1067 | 0 | 0 | 0 | 1067 |  |  |  |  |  |
| tyz3-vt28 | permit | plumbing-and-mechanical-permit | plumbing-permit |  | 2026-11 | applicant_turn | first_comment_date -> resubmitted_date | calendar | inclusive | 1067 | 0 | 0 | 0 | 1067 |  |  |  |  |  |
| tyz3-vt28 | permit | plumbing-and-mechanical-permit | plumbing-permit |  | 2026-11 | payment | fee_due_date -> paid_date | calendar | inclusive | 1067 | 0 | 0 | 0 | 1067 |  |  |  |  |  |
| tyz3-vt28 | permit | plumbing-and-mechanical-permit | plumbing-permit |  | 2026-11 | issuance | paid_date -> issued_date | calendar | inclusive | 1067 | 0 | 0 | 0 | 1067 |  |  |  |  |  |
| tyz3-vt28 | permit | plumbing-and-mechanical-permit | plumbing-permit |  | 2026-11 | total | submitted_date -> issued_date | calendar | inclusive | 1067 | 1067 | 0 | 0 | 0 | 0 | 1 | 5 |  |  |
| tyz3-vt28 | permit | plumbing-and-mechanical-permit | plumbing-permit |  | 2026-11 | total | submitted_date -> issued_date | calendar | payment-removed | 1067 | 0 | 0 | 0 | 1067 |  |  |  |  |  |
| tyz3-vt28 | permit | plumbing-and-mechanical-permit | plumbing-permit |  | 2026-11 | city_only | submitted_date -> issued_date | calendar | inclusive | 1067 | 0 | 0 | 0 | 1067 |  |  |  |  |  |
| tyz3-vt28 | permit | plumbing-and-mechanical-permit | plumbing-permit |  | 2026-12 | intake | submitted_date -> complete_date | calendar | inclusive | 197 | 0 | 0 | 0 | 197 |  |  |  |  |  |
| tyz3-vt28 | permit | plumbing-and-mechanical-permit | plumbing-permit |  | 2026-12 | city_review | complete_date -> first_comment_date | calendar | inclusive | 197 | 0 | 0 | 0 | 197 |  |  |  |  |  |
| tyz3-vt28 | permit | plumbing-and-mechanical-permit | plumbing-permit |  | 2026-12 | applicant_turn | first_comment_date -> resubmitted_date | calendar | inclusive | 197 | 0 | 0 | 0 | 197 |  |  |  |  |  |
| tyz3-vt28 | permit | plumbing-and-mechanical-permit | plumbing-permit |  | 2026-12 | payment | fee_due_date -> paid_date | calendar | inclusive | 197 | 0 | 0 | 0 | 197 |  |  |  |  |  |
| tyz3-vt28 | permit | plumbing-and-mechanical-permit | plumbing-permit |  | 2026-12 | issuance | paid_date -> issued_date | calendar | inclusive | 197 | 0 | 0 | 0 | 197 |  |  |  |  |  |
| tyz3-vt28 | permit | plumbing-and-mechanical-permit | plumbing-permit |  | 2026-12 | total | submitted_date -> issued_date | calendar | inclusive | 197 | 197 | 0 | 0 | 0 | 0 | 1 | 5.4 |  |  |
| tyz3-vt28 | permit | plumbing-and-mechanical-permit | plumbing-permit |  | 2026-12 | total | submitted_date -> issued_date | calendar | payment-removed | 197 | 0 | 0 | 0 | 197 |  |  |  |  |  |
| tyz3-vt28 | permit | plumbing-and-mechanical-permit | plumbing-permit |  | 2026-12 | city_only | submitted_date -> issued_date | calendar | inclusive | 197 | 0 | 0 | 0 | 197 |  |  |  |  |  |
| tyz3-vt28 | permit | plumbing-and-mechanical-permit | plumbing-permit |  | unassigned | intake | submitted_date -> complete_date | calendar | inclusive | 385 | 0 | 0 | 0 | 385 |  |  |  |  |  |
| tyz3-vt28 | permit | plumbing-and-mechanical-permit | plumbing-permit |  | unassigned | city_review | complete_date -> first_comment_date | calendar | inclusive | 385 | 0 | 0 | 0 | 385 |  |  |  |  |  |
| tyz3-vt28 | permit | plumbing-and-mechanical-permit | plumbing-permit |  | unassigned | applicant_turn | first_comment_date -> resubmitted_date | calendar | inclusive | 385 | 0 | 0 | 0 | 385 |  |  |  |  |  |
| tyz3-vt28 | permit | plumbing-and-mechanical-permit | plumbing-permit |  | unassigned | payment | fee_due_date -> paid_date | calendar | inclusive | 385 | 0 | 0 | 0 | 385 |  |  |  |  |  |
| tyz3-vt28 | permit | plumbing-and-mechanical-permit | plumbing-permit |  | unassigned | issuance | paid_date -> issued_date | calendar | inclusive | 385 | 0 | 0 | 0 | 385 |  |  |  |  |  |
| tyz3-vt28 | permit | plumbing-and-mechanical-permit | plumbing-permit |  | unassigned | total | submitted_date -> issued_date | calendar | inclusive | 385 | 0 | 0 | 0 | 385 |  |  |  |  |  |
| tyz3-vt28 | permit | plumbing-and-mechanical-permit | plumbing-permit |  | unassigned | total | submitted_date -> issued_date | calendar | payment-removed | 385 | 0 | 0 | 0 | 385 |  |  |  |  |  |
| tyz3-vt28 | permit | plumbing-and-mechanical-permit | plumbing-permit |  | unassigned | city_only | submitted_date -> issued_date | calendar | inclusive | 385 | 0 | 0 | 0 | 385 |  |  |  |  |  |
| tyz3-vt28 | permit | reroofing-permit | building-permit |  | 2026-06 | intake | submitted_date -> complete_date | calendar | inclusive | 21 | 0 | 0 | 0 | 21 |  |  |  |  |  |
| tyz3-vt28 | permit | reroofing-permit | building-permit |  | 2026-06 | city_review | complete_date -> first_comment_date | calendar | inclusive | 21 | 0 | 0 | 0 | 21 |  |  |  |  |  |
| tyz3-vt28 | permit | reroofing-permit | building-permit |  | 2026-06 | applicant_turn | first_comment_date -> resubmitted_date | calendar | inclusive | 21 | 0 | 0 | 0 | 21 |  |  |  |  |  |
| tyz3-vt28 | permit | reroofing-permit | building-permit |  | 2026-06 | payment | fee_due_date -> paid_date | calendar | inclusive | 21 | 0 | 0 | 0 | 21 |  |  |  |  |  |
| tyz3-vt28 | permit | reroofing-permit | building-permit |  | 2026-06 | issuance | paid_date -> issued_date | calendar | inclusive | 21 | 0 | 0 | 0 | 21 |  |  |  |  |  |
| tyz3-vt28 | permit | reroofing-permit | building-permit |  | 2026-06 | total | submitted_date -> issued_date | calendar | inclusive | 21 | 21 | 0 | 0 | 0 | 0 | 0 | 1 |  |  |
| tyz3-vt28 | permit | reroofing-permit | building-permit |  | 2026-06 | total | submitted_date -> issued_date | calendar | payment-removed | 21 | 0 | 0 | 0 | 21 |  |  |  |  |  |
| tyz3-vt28 | permit | reroofing-permit | building-permit |  | 2026-06 | city_only | submitted_date -> issued_date | calendar | inclusive | 21 | 0 | 0 | 0 | 21 |  |  |  |  |  |
| tyz3-vt28 | permit | reroofing-permit | building-permit |  | 2026-07 | intake | submitted_date -> complete_date | calendar | inclusive | 364 | 0 | 0 | 0 | 364 |  |  |  |  |  |
| tyz3-vt28 | permit | reroofing-permit | building-permit |  | 2026-07 | city_review | complete_date -> first_comment_date | calendar | inclusive | 364 | 0 | 0 | 0 | 364 |  |  |  |  |  |
| tyz3-vt28 | permit | reroofing-permit | building-permit |  | 2026-07 | applicant_turn | first_comment_date -> resubmitted_date | calendar | inclusive | 364 | 0 | 0 | 0 | 364 |  |  |  |  |  |
| tyz3-vt28 | permit | reroofing-permit | building-permit |  | 2026-07 | payment | fee_due_date -> paid_date | calendar | inclusive | 364 | 0 | 0 | 0 | 364 |  |  |  |  |  |
| tyz3-vt28 | permit | reroofing-permit | building-permit |  | 2026-07 | issuance | paid_date -> issued_date | calendar | inclusive | 364 | 0 | 0 | 0 | 364 |  |  |  |  |  |
| tyz3-vt28 | permit | reroofing-permit | building-permit |  | 2026-07 | total | submitted_date -> issued_date | calendar | inclusive | 364 | 364 | 0 | 0 | 0 | 1 | 2 | 7 |  |  |
| tyz3-vt28 | permit | reroofing-permit | building-permit |  | 2026-07 | total | submitted_date -> issued_date | calendar | payment-removed | 364 | 0 | 0 | 0 | 364 |  |  |  |  |  |
| tyz3-vt28 | permit | reroofing-permit | building-permit |  | 2026-07 | city_only | submitted_date -> issued_date | calendar | inclusive | 364 | 0 | 0 | 0 | 364 |  |  |  |  |  |
| tyz3-vt28 | permit | reroofing-permit | building-permit |  | 2026-08 | intake | submitted_date -> complete_date | calendar | inclusive | 354 | 0 | 0 | 0 | 354 |  |  |  |  |  |
| tyz3-vt28 | permit | reroofing-permit | building-permit |  | 2026-08 | city_review | complete_date -> first_comment_date | calendar | inclusive | 354 | 0 | 0 | 0 | 354 |  |  |  |  |  |
| tyz3-vt28 | permit | reroofing-permit | building-permit |  | 2026-08 | applicant_turn | first_comment_date -> resubmitted_date | calendar | inclusive | 354 | 0 | 0 | 0 | 354 |  |  |  |  |  |
| tyz3-vt28 | permit | reroofing-permit | building-permit |  | 2026-08 | payment | fee_due_date -> paid_date | calendar | inclusive | 354 | 0 | 0 | 0 | 354 |  |  |  |  |  |
| tyz3-vt28 | permit | reroofing-permit | building-permit |  | 2026-08 | issuance | paid_date -> issued_date | calendar | inclusive | 354 | 0 | 0 | 0 | 354 |  |  |  |  |  |
| tyz3-vt28 | permit | reroofing-permit | building-permit |  | 2026-08 | total | submitted_date -> issued_date | calendar | inclusive | 354 | 354 | 0 | 0 | 0 | 1 | 4 | 9 |  |  |
| tyz3-vt28 | permit | reroofing-permit | building-permit |  | 2026-08 | total | submitted_date -> issued_date | calendar | payment-removed | 354 | 0 | 0 | 0 | 354 |  |  |  |  |  |
| tyz3-vt28 | permit | reroofing-permit | building-permit |  | 2026-08 | city_only | submitted_date -> issued_date | calendar | inclusive | 354 | 0 | 0 | 0 | 354 |  |  |  |  |  |
| tyz3-vt28 | permit | reroofing-permit | building-permit |  | 2026-09 | intake | submitted_date -> complete_date | calendar | inclusive | 384 | 0 | 0 | 0 | 384 |  |  |  |  |  |
| tyz3-vt28 | permit | reroofing-permit | building-permit |  | 2026-09 | city_review | complete_date -> first_comment_date | calendar | inclusive | 384 | 0 | 0 | 0 | 384 |  |  |  |  |  |
| tyz3-vt28 | permit | reroofing-permit | building-permit |  | 2026-09 | applicant_turn | first_comment_date -> resubmitted_date | calendar | inclusive | 384 | 0 | 0 | 0 | 384 |  |  |  |  |  |
| tyz3-vt28 | permit | reroofing-permit | building-permit |  | 2026-09 | payment | fee_due_date -> paid_date | calendar | inclusive | 384 | 0 | 0 | 0 | 384 |  |  |  |  |  |
| tyz3-vt28 | permit | reroofing-permit | building-permit |  | 2026-09 | issuance | paid_date -> issued_date | calendar | inclusive | 384 | 0 | 0 | 0 | 384 |  |  |  |  |  |
| tyz3-vt28 | permit | reroofing-permit | building-permit |  | 2026-09 | total | submitted_date -> issued_date | calendar | inclusive | 384 | 384 | 0 | 0 | 0 | 2 | 6 | 11 |  |  |
| tyz3-vt28 | permit | reroofing-permit | building-permit |  | 2026-09 | total | submitted_date -> issued_date | calendar | payment-removed | 384 | 0 | 0 | 0 | 384 |  |  |  |  |  |
| tyz3-vt28 | permit | reroofing-permit | building-permit |  | 2026-09 | city_only | submitted_date -> issued_date | calendar | inclusive | 384 | 0 | 0 | 0 | 384 |  |  |  |  |  |
| tyz3-vt28 | permit | reroofing-permit | building-permit |  | 2026-10 | intake | submitted_date -> complete_date | calendar | inclusive | 471 | 0 | 0 | 0 | 471 |  |  |  |  |  |
| tyz3-vt28 | permit | reroofing-permit | building-permit |  | 2026-10 | city_review | complete_date -> first_comment_date | calendar | inclusive | 471 | 0 | 0 | 0 | 471 |  |  |  |  |  |
| tyz3-vt28 | permit | reroofing-permit | building-permit |  | 2026-10 | applicant_turn | first_comment_date -> resubmitted_date | calendar | inclusive | 471 | 0 | 0 | 0 | 471 |  |  |  |  |  |
| tyz3-vt28 | permit | reroofing-permit | building-permit |  | 2026-10 | payment | fee_due_date -> paid_date | calendar | inclusive | 471 | 0 | 0 | 0 | 471 |  |  |  |  |  |
| tyz3-vt28 | permit | reroofing-permit | building-permit |  | 2026-10 | issuance | paid_date -> issued_date | calendar | inclusive | 471 | 0 | 0 | 0 | 471 |  |  |  |  |  |
| tyz3-vt28 | permit | reroofing-permit | building-permit |  | 2026-10 | total | submitted_date -> issued_date | calendar | inclusive | 471 | 471 | 0 | 0 | 0 | 1 | 3 | 9 |  |  |
| tyz3-vt28 | permit | reroofing-permit | building-permit |  | 2026-10 | total | submitted_date -> issued_date | calendar | payment-removed | 471 | 0 | 0 | 0 | 471 |  |  |  |  |  |
| tyz3-vt28 | permit | reroofing-permit | building-permit |  | 2026-10 | city_only | submitted_date -> issued_date | calendar | inclusive | 471 | 0 | 0 | 0 | 471 |  |  |  |  |  |
| tyz3-vt28 | permit | reroofing-permit | building-permit |  | 2026-11 | intake | submitted_date -> complete_date | calendar | inclusive | 306 | 0 | 0 | 0 | 306 |  |  |  |  |  |
| tyz3-vt28 | permit | reroofing-permit | building-permit |  | 2026-11 | city_review | complete_date -> first_comment_date | calendar | inclusive | 306 | 0 | 0 | 0 | 306 |  |  |  |  |  |
| tyz3-vt28 | permit | reroofing-permit | building-permit |  | 2026-11 | applicant_turn | first_comment_date -> resubmitted_date | calendar | inclusive | 306 | 0 | 0 | 0 | 306 |  |  |  |  |  |
| tyz3-vt28 | permit | reroofing-permit | building-permit |  | 2026-11 | payment | fee_due_date -> paid_date | calendar | inclusive | 306 | 0 | 0 | 0 | 306 |  |  |  |  |  |
| tyz3-vt28 | permit | reroofing-permit | building-permit |  | 2026-11 | issuance | paid_date -> issued_date | calendar | inclusive | 306 | 0 | 0 | 0 | 306 |  |  |  |  |  |
| tyz3-vt28 | permit | reroofing-permit | building-permit |  | 2026-11 | total | submitted_date -> issued_date | calendar | inclusive | 306 | 306 | 0 | 0 | 0 | 1 | 4 | 11 |  |  |
| tyz3-vt28 | permit | reroofing-permit | building-permit |  | 2026-11 | total | submitted_date -> issued_date | calendar | payment-removed | 306 | 0 | 0 | 0 | 306 |  |  |  |  |  |
| tyz3-vt28 | permit | reroofing-permit | building-permit |  | 2026-11 | city_only | submitted_date -> issued_date | calendar | inclusive | 306 | 0 | 0 | 0 | 306 |  |  |  |  |  |
| tyz3-vt28 | permit | reroofing-permit | building-permit |  | 2026-12 | intake | submitted_date -> complete_date | calendar | inclusive | 60 | 0 | 0 | 0 | 60 |  |  |  |  |  |
| tyz3-vt28 | permit | reroofing-permit | building-permit |  | 2026-12 | city_review | complete_date -> first_comment_date | calendar | inclusive | 60 | 0 | 0 | 0 | 60 |  |  |  |  |  |
| tyz3-vt28 | permit | reroofing-permit | building-permit |  | 2026-12 | applicant_turn | first_comment_date -> resubmitted_date | calendar | inclusive | 60 | 0 | 0 | 0 | 60 |  |  |  |  |  |
| tyz3-vt28 | permit | reroofing-permit | building-permit |  | 2026-12 | payment | fee_due_date -> paid_date | calendar | inclusive | 60 | 0 | 0 | 0 | 60 |  |  |  |  |  |
| tyz3-vt28 | permit | reroofing-permit | building-permit |  | 2026-12 | issuance | paid_date -> issued_date | calendar | inclusive | 60 | 0 | 0 | 0 | 60 |  |  |  |  |  |
| tyz3-vt28 | permit | reroofing-permit | building-permit |  | 2026-12 | total | submitted_date -> issued_date | calendar | inclusive | 60 | 60 | 0 | 0 | 0 | 0 | 4.25 | 11 |  |  |
| tyz3-vt28 | permit | reroofing-permit | building-permit |  | 2026-12 | total | submitted_date -> issued_date | calendar | payment-removed | 60 | 0 | 0 | 0 | 60 |  |  |  |  |  |
| tyz3-vt28 | permit | reroofing-permit | building-permit |  | 2026-12 | city_only | submitted_date -> issued_date | calendar | inclusive | 60 | 0 | 0 | 0 | 60 |  |  |  |  |  |
| tyz3-vt28 | permit | reroofing-permit | building-permit |  | unassigned | intake | submitted_date -> complete_date | calendar | inclusive | 149 | 0 | 0 | 0 | 149 |  |  |  |  |  |
| tyz3-vt28 | permit | reroofing-permit | building-permit |  | unassigned | city_review | complete_date -> first_comment_date | calendar | inclusive | 149 | 0 | 0 | 0 | 149 |  |  |  |  |  |
| tyz3-vt28 | permit | reroofing-permit | building-permit |  | unassigned | applicant_turn | first_comment_date -> resubmitted_date | calendar | inclusive | 149 | 0 | 0 | 0 | 149 |  |  |  |  |  |
| tyz3-vt28 | permit | reroofing-permit | building-permit |  | unassigned | payment | fee_due_date -> paid_date | calendar | inclusive | 149 | 0 | 0 | 0 | 149 |  |  |  |  |  |
| tyz3-vt28 | permit | reroofing-permit | building-permit |  | unassigned | issuance | paid_date -> issued_date | calendar | inclusive | 149 | 0 | 0 | 0 | 149 |  |  |  |  |  |
| tyz3-vt28 | permit | reroofing-permit | building-permit |  | unassigned | total | submitted_date -> issued_date | calendar | inclusive | 149 | 0 | 0 | 0 | 149 |  |  |  |  |  |
| tyz3-vt28 | permit | reroofing-permit | building-permit |  | unassigned | total | submitted_date -> issued_date | calendar | payment-removed | 149 | 0 | 0 | 0 | 149 |  |  |  |  |  |
| tyz3-vt28 | permit | reroofing-permit | building-permit |  | unassigned | city_only | submitted_date -> issued_date | calendar | inclusive | 149 | 0 | 0 | 0 | 149 |  |  |  |  |  |
| tyz3-vt28 | permit | reroofing-permit | unknown |  | unassigned | intake | submitted_date -> complete_date | calendar | inclusive | 1 | 0 | 0 | 0 | 1 |  |  |  |  |  |
| tyz3-vt28 | permit | reroofing-permit | unknown |  | unassigned | city_review | complete_date -> first_comment_date | calendar | inclusive | 1 | 0 | 0 | 0 | 1 |  |  |  |  |  |
| tyz3-vt28 | permit | reroofing-permit | unknown |  | unassigned | applicant_turn | first_comment_date -> resubmitted_date | calendar | inclusive | 1 | 0 | 0 | 0 | 1 |  |  |  |  |  |
| tyz3-vt28 | permit | reroofing-permit | unknown |  | unassigned | payment | fee_due_date -> paid_date | calendar | inclusive | 1 | 0 | 0 | 0 | 1 |  |  |  |  |  |
| tyz3-vt28 | permit | reroofing-permit | unknown |  | unassigned | issuance | paid_date -> issued_date | calendar | inclusive | 1 | 0 | 0 | 0 | 1 |  |  |  |  |  |
| tyz3-vt28 | permit | reroofing-permit | unknown |  | unassigned | total | submitted_date -> issued_date | calendar | inclusive | 1 | 0 | 0 | 0 | 1 |  |  |  |  |  |
| tyz3-vt28 | permit | reroofing-permit | unknown |  | unassigned | total | submitted_date -> issued_date | calendar | payment-removed | 1 | 0 | 0 | 0 | 1 |  |  |  |  |  |
| tyz3-vt28 | permit | reroofing-permit | unknown |  | unassigned | city_only | submitted_date -> issued_date | calendar | inclusive | 1 | 0 | 0 | 0 | 1 |  |  |  |  |  |
| tyz3-vt28 | permit | sign-or-awning-permit | building-permit |  | 2026-07 | intake | submitted_date -> complete_date | calendar | inclusive | 5 | 0 | 0 | 0 | 5 |  |  |  |  |  |
| tyz3-vt28 | permit | sign-or-awning-permit | building-permit |  | 2026-07 | city_review | complete_date -> first_comment_date | calendar | inclusive | 5 | 0 | 0 | 0 | 5 |  |  |  |  |  |
| tyz3-vt28 | permit | sign-or-awning-permit | building-permit |  | 2026-07 | applicant_turn | first_comment_date -> resubmitted_date | calendar | inclusive | 5 | 0 | 0 | 0 | 5 |  |  |  |  |  |
| tyz3-vt28 | permit | sign-or-awning-permit | building-permit |  | 2026-07 | payment | fee_due_date -> paid_date | calendar | inclusive | 5 | 0 | 0 | 0 | 5 |  |  |  |  |  |
| tyz3-vt28 | permit | sign-or-awning-permit | building-permit |  | 2026-07 | issuance | paid_date -> issued_date | calendar | inclusive | 5 | 0 | 0 | 0 | 5 |  |  |  |  |  |
| tyz3-vt28 | permit | sign-or-awning-permit | building-permit |  | 2026-07 | total | submitted_date -> issued_date | calendar | inclusive | 5 | 5 | 0 | 0 | 0 | 18 | 19 | 20.2 |  |  |
| tyz3-vt28 | permit | sign-or-awning-permit | building-permit |  | 2026-07 | total | submitted_date -> issued_date | calendar | payment-removed | 5 | 0 | 0 | 0 | 5 |  |  |  |  |  |
| tyz3-vt28 | permit | sign-or-awning-permit | building-permit |  | 2026-07 | city_only | submitted_date -> issued_date | calendar | inclusive | 5 | 0 | 0 | 0 | 5 |  |  |  |  |  |
| tyz3-vt28 | permit | sign-or-awning-permit | building-permit |  | 2026-08 | intake | submitted_date -> complete_date | calendar | inclusive | 12 | 0 | 0 | 0 | 12 |  |  |  |  |  |
| tyz3-vt28 | permit | sign-or-awning-permit | building-permit |  | 2026-08 | city_review | complete_date -> first_comment_date | calendar | inclusive | 12 | 0 | 0 | 0 | 12 |  |  |  |  |  |
| tyz3-vt28 | permit | sign-or-awning-permit | building-permit |  | 2026-08 | applicant_turn | first_comment_date -> resubmitted_date | calendar | inclusive | 12 | 0 | 0 | 0 | 12 |  |  |  |  |  |
| tyz3-vt28 | permit | sign-or-awning-permit | building-permit |  | 2026-08 | payment | fee_due_date -> paid_date | calendar | inclusive | 12 | 0 | 0 | 0 | 12 |  |  |  |  |  |
| tyz3-vt28 | permit | sign-or-awning-permit | building-permit |  | 2026-08 | issuance | paid_date -> issued_date | calendar | inclusive | 12 | 0 | 0 | 0 | 12 |  |  |  |  |  |
| tyz3-vt28 | permit | sign-or-awning-permit | building-permit |  | 2026-08 | total | submitted_date -> issued_date | calendar | inclusive | 12 | 12 | 0 | 0 | 0 | 26.5 | 38.25 | 40.8 |  |  |
| tyz3-vt28 | permit | sign-or-awning-permit | building-permit |  | 2026-08 | total | submitted_date -> issued_date | calendar | payment-removed | 12 | 0 | 0 | 0 | 12 |  |  |  |  |  |
| tyz3-vt28 | permit | sign-or-awning-permit | building-permit |  | 2026-08 | city_only | submitted_date -> issued_date | calendar | inclusive | 12 | 0 | 0 | 0 | 12 |  |  |  |  |  |
| tyz3-vt28 | permit | sign-or-awning-permit | building-permit |  | 2026-09 | intake | submitted_date -> complete_date | calendar | inclusive | 19 | 0 | 0 | 0 | 19 |  |  |  |  |  |
| tyz3-vt28 | permit | sign-or-awning-permit | building-permit |  | 2026-09 | city_review | complete_date -> first_comment_date | calendar | inclusive | 19 | 0 | 0 | 0 | 19 |  |  |  |  |  |
| tyz3-vt28 | permit | sign-or-awning-permit | building-permit |  | 2026-09 | applicant_turn | first_comment_date -> resubmitted_date | calendar | inclusive | 19 | 0 | 0 | 0 | 19 |  |  |  |  |  |
| tyz3-vt28 | permit | sign-or-awning-permit | building-permit |  | 2026-09 | payment | fee_due_date -> paid_date | calendar | inclusive | 19 | 0 | 0 | 0 | 19 |  |  |  |  |  |
| tyz3-vt28 | permit | sign-or-awning-permit | building-permit |  | 2026-09 | issuance | paid_date -> issued_date | calendar | inclusive | 19 | 0 | 0 | 0 | 19 |  |  |  |  |  |
| tyz3-vt28 | permit | sign-or-awning-permit | building-permit |  | 2026-09 | total | submitted_date -> issued_date | calendar | inclusive | 19 | 19 | 0 | 0 | 0 | 40 | 52 | 68 |  |  |
| tyz3-vt28 | permit | sign-or-awning-permit | building-permit |  | 2026-09 | total | submitted_date -> issued_date | calendar | payment-removed | 19 | 0 | 0 | 0 | 19 |  |  |  |  |  |
| tyz3-vt28 | permit | sign-or-awning-permit | building-permit |  | 2026-09 | city_only | submitted_date -> issued_date | calendar | inclusive | 19 | 0 | 0 | 0 | 19 |  |  |  |  |  |
| tyz3-vt28 | permit | sign-or-awning-permit | building-permit |  | 2026-10 | intake | submitted_date -> complete_date | calendar | inclusive | 16 | 0 | 0 | 0 | 16 |  |  |  |  |  |
| tyz3-vt28 | permit | sign-or-awning-permit | building-permit |  | 2026-10 | city_review | complete_date -> first_comment_date | calendar | inclusive | 16 | 0 | 0 | 0 | 16 |  |  |  |  |  |
| tyz3-vt28 | permit | sign-or-awning-permit | building-permit |  | 2026-10 | applicant_turn | first_comment_date -> resubmitted_date | calendar | inclusive | 16 | 0 | 0 | 0 | 16 |  |  |  |  |  |
| tyz3-vt28 | permit | sign-or-awning-permit | building-permit |  | 2026-10 | payment | fee_due_date -> paid_date | calendar | inclusive | 16 | 0 | 0 | 0 | 16 |  |  |  |  |  |
| tyz3-vt28 | permit | sign-or-awning-permit | building-permit |  | 2026-10 | issuance | paid_date -> issued_date | calendar | inclusive | 16 | 0 | 0 | 0 | 16 |  |  |  |  |  |
| tyz3-vt28 | permit | sign-or-awning-permit | building-permit |  | 2026-10 | total | submitted_date -> issued_date | calendar | inclusive | 16 | 16 | 0 | 0 | 0 | 31.5 | 43 | 60.5 |  |  |
| tyz3-vt28 | permit | sign-or-awning-permit | building-permit |  | 2026-10 | total | submitted_date -> issued_date | calendar | payment-removed | 16 | 0 | 0 | 0 | 16 |  |  |  |  |  |
| tyz3-vt28 | permit | sign-or-awning-permit | building-permit |  | 2026-10 | city_only | submitted_date -> issued_date | calendar | inclusive | 16 | 0 | 0 | 0 | 16 |  |  |  |  |  |
| tyz3-vt28 | permit | sign-or-awning-permit | building-permit |  | 2026-11 | intake | submitted_date -> complete_date | calendar | inclusive | 25 | 0 | 0 | 0 | 25 |  |  |  |  |  |
| tyz3-vt28 | permit | sign-or-awning-permit | building-permit |  | 2026-11 | city_review | complete_date -> first_comment_date | calendar | inclusive | 25 | 0 | 0 | 0 | 25 |  |  |  |  |  |
| tyz3-vt28 | permit | sign-or-awning-permit | building-permit |  | 2026-11 | applicant_turn | first_comment_date -> resubmitted_date | calendar | inclusive | 25 | 0 | 0 | 0 | 25 |  |  |  |  |  |
| tyz3-vt28 | permit | sign-or-awning-permit | building-permit |  | 2026-11 | payment | fee_due_date -> paid_date | calendar | inclusive | 25 | 0 | 0 | 0 | 25 |  |  |  |  |  |
| tyz3-vt28 | permit | sign-or-awning-permit | building-permit |  | 2026-11 | issuance | paid_date -> issued_date | calendar | inclusive | 25 | 0 | 0 | 0 | 25 |  |  |  |  |  |
| tyz3-vt28 | permit | sign-or-awning-permit | building-permit |  | 2026-11 | total | submitted_date -> issued_date | calendar | inclusive | 25 | 25 | 0 | 0 | 0 | 35 | 65 | 79.8 |  |  |
| tyz3-vt28 | permit | sign-or-awning-permit | building-permit |  | 2026-11 | total | submitted_date -> issued_date | calendar | payment-removed | 25 | 0 | 0 | 0 | 25 |  |  |  |  |  |
| tyz3-vt28 | permit | sign-or-awning-permit | building-permit |  | 2026-11 | city_only | submitted_date -> issued_date | calendar | inclusive | 25 | 0 | 0 | 0 | 25 |  |  |  |  |  |
| tyz3-vt28 | permit | sign-or-awning-permit | building-permit |  | 2026-12 | intake | submitted_date -> complete_date | calendar | inclusive | 4 | 0 | 0 | 0 | 4 |  |  |  |  |  |
| tyz3-vt28 | permit | sign-or-awning-permit | building-permit |  | 2026-12 | city_review | complete_date -> first_comment_date | calendar | inclusive | 4 | 0 | 0 | 0 | 4 |  |  |  |  |  |
| tyz3-vt28 | permit | sign-or-awning-permit | building-permit |  | 2026-12 | applicant_turn | first_comment_date -> resubmitted_date | calendar | inclusive | 4 | 0 | 0 | 0 | 4 |  |  |  |  |  |
| tyz3-vt28 | permit | sign-or-awning-permit | building-permit |  | 2026-12 | payment | fee_due_date -> paid_date | calendar | inclusive | 4 | 0 | 0 | 0 | 4 |  |  |  |  |  |
| tyz3-vt28 | permit | sign-or-awning-permit | building-permit |  | 2026-12 | issuance | paid_date -> issued_date | calendar | inclusive | 4 | 0 | 0 | 0 | 4 |  |  |  |  |  |
| tyz3-vt28 | permit | sign-or-awning-permit | building-permit |  | 2026-12 | total | submitted_date -> issued_date | calendar | inclusive | 4 | 4 | 0 | 0 | 0 | 67.5 | 82.25 | 93.5 |  |  |
| tyz3-vt28 | permit | sign-or-awning-permit | building-permit |  | 2026-12 | total | submitted_date -> issued_date | calendar | payment-removed | 4 | 0 | 0 | 0 | 4 |  |  |  |  |  |
| tyz3-vt28 | permit | sign-or-awning-permit | building-permit |  | 2026-12 | city_only | submitted_date -> issued_date | calendar | inclusive | 4 | 0 | 0 | 0 | 4 |  |  |  |  |  |
| tyz3-vt28 | permit | sign-or-awning-permit | building-permit |  | unassigned | intake | submitted_date -> complete_date | calendar | inclusive | 88 | 0 | 0 | 0 | 88 |  |  |  |  |  |
| tyz3-vt28 | permit | sign-or-awning-permit | building-permit |  | unassigned | city_review | complete_date -> first_comment_date | calendar | inclusive | 88 | 0 | 0 | 0 | 88 |  |  |  |  |  |
| tyz3-vt28 | permit | sign-or-awning-permit | building-permit |  | unassigned | applicant_turn | first_comment_date -> resubmitted_date | calendar | inclusive | 88 | 0 | 0 | 0 | 88 |  |  |  |  |  |
| tyz3-vt28 | permit | sign-or-awning-permit | building-permit |  | unassigned | payment | fee_due_date -> paid_date | calendar | inclusive | 88 | 0 | 0 | 0 | 88 |  |  |  |  |  |
| tyz3-vt28 | permit | sign-or-awning-permit | building-permit |  | unassigned | issuance | paid_date -> issued_date | calendar | inclusive | 88 | 0 | 0 | 0 | 88 |  |  |  |  |  |
| tyz3-vt28 | permit | sign-or-awning-permit | building-permit |  | unassigned | total | submitted_date -> issued_date | calendar | inclusive | 88 | 0 | 0 | 0 | 88 |  |  |  |  |  |
| tyz3-vt28 | permit | sign-or-awning-permit | building-permit |  | unassigned | total | submitted_date -> issued_date | calendar | payment-removed | 88 | 0 | 0 | 0 | 88 |  |  |  |  |  |
| tyz3-vt28 | permit | sign-or-awning-permit | building-permit |  | unassigned | city_only | submitted_date -> issued_date | calendar | inclusive | 88 | 0 | 0 | 0 | 88 |  |  |  |  |  |
| tyz3-vt28 | preapplication | special-event-intake-form | unknown |  | 2026-02 | other_review | event_start_date -> event_end_date | calendar | inclusive | 24 | 0 | 0 | 0 | 24 |  |  |  |  |  |
| tyz3-vt28 | preapplication | special-event-intake-form | unknown |  | 2026-03 | other_review | event_start_date -> event_end_date | calendar | inclusive | 66 | 0 | 0 | 0 | 66 |  |  |  |  |  |
| tyz3-vt28 | preapplication | special-event-intake-form | unknown |  | 2026-04 | other_review | event_start_date -> event_end_date | calendar | inclusive | 47 | 0 | 0 | 0 | 47 |  |  |  |  |  |
| tyz3-vt28 | preapplication | special-event-intake-form | unknown |  | 2026-05 | other_review | event_start_date -> event_end_date | calendar | inclusive | 84 | 0 | 0 | 0 | 84 |  |  |  |  |  |
| tyz3-vt28 | preapplication | special-event-intake-form | unknown |  | 2026-06 | other_review | event_start_date -> event_end_date | calendar | inclusive | 52 | 0 | 0 | 0 | 52 |  |  |  |  |  |
| tyz3-vt28 | preapplication | special-event-intake-form | unknown |  | 2026-07 | other_review | event_start_date -> event_end_date | calendar | inclusive | 87 | 0 | 0 | 0 | 87 |  |  |  |  |  |
| tyz3-vt28 | preapplication | special-event-intake-form | unknown |  | 2026-08 | other_review | event_start_date -> event_end_date | calendar | inclusive | 58 | 0 | 0 | 0 | 58 |  |  |  |  |  |
| tyz3-vt28 | preapplication | special-event-intake-form | unknown |  | 2026-09 | other_review | event_start_date -> event_end_date | calendar | inclusive | 65 | 0 | 0 | 0 | 65 |  |  |  |  |  |
| tyz3-vt28 | preapplication | special-event-intake-form | unknown |  | 2026-10 | other_review | event_start_date -> event_end_date | calendar | inclusive | 38 | 0 | 0 | 0 | 38 |  |  |  |  |  |
| tyz3-vt28 | preapplication | special-event-intake-form | unknown |  | 2026-11 | other_review | event_start_date -> event_end_date | calendar | inclusive | 17 | 0 | 0 | 0 | 17 |  |  |  |  |  |
| tyz3-vt28 | preapplication | special-event-intake-form | unknown |  | 2026-12 | other_review | event_start_date -> event_end_date | calendar | inclusive | 3 | 0 | 0 | 0 | 3 |  |  |  |  |  |
| tyz3-vt28 | preapplication | special-event-intake-form | unknown |  | unassigned | other_review | event_start_date -> event_end_date | calendar | inclusive | 39 | 0 | 0 | 0 | 39 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-02 | intake | submitted_date -> complete_date | source-business | inclusive | 85 | 0 | 0 | 0 | 85 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-02 | city_review | complete_date -> first_comment_date | source-business | inclusive | 85 | 0 | 0 | 0 | 85 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-02 | applicant_turn | first_comment_date -> resubmitted_date | source-business | inclusive | 85 | 0 | 0 | 0 | 85 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-02 | payment | fee_due_date -> paid_date | source-business | inclusive | 85 | 0 | 0 | 0 | 85 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-02 | issuance | paid_date -> issued_date | source-business | inclusive | 85 | 0 | 0 | 0 | 85 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-02 | total | submitted_date -> issued_date | source-business | inclusive | 85 | 85 | 0 | 0 | 0 | 2 | 4 | 5.6 | 2 | 61.18 |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-02 | total | submitted_date -> issued_date | source-business | payment-removed | 85 | 0 | 0 | 0 | 85 |  |  |  | 2 |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-02 | city_only | submitted_date -> issued_date | source-business | inclusive | 85 | 0 | 0 | 0 | 85 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-03 | intake | submitted_date -> complete_date | source-business | inclusive | 199 | 0 | 0 | 0 | 199 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-03 | city_review | complete_date -> first_comment_date | source-business | inclusive | 199 | 0 | 0 | 0 | 199 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-03 | applicant_turn | first_comment_date -> resubmitted_date | source-business | inclusive | 199 | 0 | 0 | 0 | 199 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-03 | payment | fee_due_date -> paid_date | source-business | inclusive | 199 | 0 | 0 | 0 | 199 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-03 | issuance | paid_date -> issued_date | source-business | inclusive | 199 | 0 | 0 | 0 | 199 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-03 | total | submitted_date -> issued_date | source-business | inclusive | 199 | 199 | 0 | 0 | 0 | 2 | 4 | 6.2 | 2 | 52.26 |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-03 | total | submitted_date -> issued_date | source-business | payment-removed | 199 | 0 | 0 | 0 | 199 |  |  |  | 2 |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-03 | city_only | submitted_date -> issued_date | source-business | inclusive | 199 | 0 | 0 | 0 | 199 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-04 | intake | submitted_date -> complete_date | source-business | inclusive | 178 | 0 | 0 | 0 | 178 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-04 | city_review | complete_date -> first_comment_date | source-business | inclusive | 178 | 0 | 0 | 0 | 178 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-04 | applicant_turn | first_comment_date -> resubmitted_date | source-business | inclusive | 178 | 0 | 0 | 0 | 178 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-04 | payment | fee_due_date -> paid_date | source-business | inclusive | 178 | 0 | 0 | 0 | 178 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-04 | issuance | paid_date -> issued_date | source-business | inclusive | 178 | 0 | 0 | 0 | 178 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-04 | total | submitted_date -> issued_date | source-business | inclusive | 178 | 178 | 0 | 0 | 0 | 3 | 6 | 10.3 | 2 | 43.82 |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-04 | total | submitted_date -> issued_date | source-business | payment-removed | 178 | 0 | 0 | 0 | 178 |  |  |  | 2 |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-04 | city_only | submitted_date -> issued_date | source-business | inclusive | 178 | 0 | 0 | 0 | 178 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-05 | intake | submitted_date -> complete_date | source-business | inclusive | 200 | 0 | 0 | 0 | 200 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-05 | city_review | complete_date -> first_comment_date | source-business | inclusive | 200 | 0 | 0 | 0 | 200 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-05 | applicant_turn | first_comment_date -> resubmitted_date | source-business | inclusive | 200 | 0 | 0 | 0 | 200 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-05 | payment | fee_due_date -> paid_date | source-business | inclusive | 200 | 0 | 0 | 0 | 200 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-05 | issuance | paid_date -> issued_date | source-business | inclusive | 200 | 0 | 0 | 0 | 200 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-05 | total | submitted_date -> issued_date | source-business | inclusive | 200 | 200 | 0 | 0 | 0 | 3 | 5 | 9 | 2 | 32.5 |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-05 | total | submitted_date -> issued_date | source-business | payment-removed | 200 | 0 | 0 | 0 | 200 |  |  |  | 2 |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-05 | city_only | submitted_date -> issued_date | source-business | inclusive | 200 | 0 | 0 | 0 | 200 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-06 | intake | submitted_date -> complete_date | source-business | inclusive | 216 | 0 | 0 | 0 | 216 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-06 | city_review | complete_date -> first_comment_date | source-business | inclusive | 216 | 0 | 0 | 0 | 216 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-06 | applicant_turn | first_comment_date -> resubmitted_date | source-business | inclusive | 216 | 0 | 0 | 0 | 216 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-06 | payment | fee_due_date -> paid_date | source-business | inclusive | 216 | 0 | 0 | 0 | 216 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-06 | issuance | paid_date -> issued_date | source-business | inclusive | 216 | 0 | 0 | 0 | 216 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-06 | total | submitted_date -> issued_date | source-business | inclusive | 216 | 216 | 0 | 0 | 0 | 5 | 9 | 20.5 | 2 | 23.61 |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-06 | total | submitted_date -> issued_date | source-business | payment-removed | 216 | 0 | 0 | 0 | 216 |  |  |  | 2 |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-06 | city_only | submitted_date -> issued_date | source-business | inclusive | 216 | 0 | 0 | 0 | 216 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-07 | intake | submitted_date -> complete_date | source-business | inclusive | 210 | 0 | 0 | 0 | 210 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-07 | city_review | complete_date -> first_comment_date | source-business | inclusive | 210 | 0 | 0 | 0 | 210 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-07 | applicant_turn | first_comment_date -> resubmitted_date | source-business | inclusive | 210 | 0 | 0 | 0 | 210 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-07 | payment | fee_due_date -> paid_date | source-business | inclusive | 210 | 0 | 0 | 0 | 210 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-07 | issuance | paid_date -> issued_date | source-business | inclusive | 210 | 0 | 0 | 0 | 210 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-07 | total | submitted_date -> issued_date | source-business | inclusive | 210 | 210 | 0 | 0 | 0 | 4 | 7 | 15 | 2 | 29.05 |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-07 | total | submitted_date -> issued_date | source-business | payment-removed | 210 | 0 | 0 | 0 | 210 |  |  |  | 2 |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-07 | city_only | submitted_date -> issued_date | source-business | inclusive | 210 | 0 | 0 | 0 | 210 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-08 | intake | submitted_date -> complete_date | source-business | inclusive | 213 | 0 | 0 | 0 | 213 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-08 | city_review | complete_date -> first_comment_date | source-business | inclusive | 213 | 0 | 0 | 0 | 213 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-08 | applicant_turn | first_comment_date -> resubmitted_date | source-business | inclusive | 213 | 0 | 0 | 0 | 213 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-08 | payment | fee_due_date -> paid_date | source-business | inclusive | 213 | 0 | 0 | 0 | 213 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-08 | issuance | paid_date -> issued_date | source-business | inclusive | 213 | 0 | 0 | 0 | 213 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-08 | total | submitted_date -> issued_date | source-business | inclusive | 213 | 213 | 0 | 0 | 0 | 4 | 8 | 21.8 | 2 | 23.47 |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-08 | total | submitted_date -> issued_date | source-business | payment-removed | 213 | 0 | 0 | 0 | 213 |  |  |  | 2 |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-08 | city_only | submitted_date -> issued_date | source-business | inclusive | 213 | 0 | 0 | 0 | 213 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-09 | intake | submitted_date -> complete_date | source-business | inclusive | 196 | 0 | 0 | 0 | 196 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-09 | city_review | complete_date -> first_comment_date | source-business | inclusive | 196 | 0 | 0 | 0 | 196 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-09 | applicant_turn | first_comment_date -> resubmitted_date | source-business | inclusive | 196 | 0 | 0 | 0 | 196 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-09 | payment | fee_due_date -> paid_date | source-business | inclusive | 196 | 0 | 0 | 0 | 196 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-09 | issuance | paid_date -> issued_date | source-business | inclusive | 196 | 0 | 0 | 0 | 196 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-09 | total | submitted_date -> issued_date | source-business | inclusive | 196 | 196 | 0 | 0 | 0 | 5 | 8 | 14 | 2 | 7.65 |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-09 | total | submitted_date -> issued_date | source-business | payment-removed | 196 | 0 | 0 | 0 | 196 |  |  |  | 2 |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-09 | city_only | submitted_date -> issued_date | source-business | inclusive | 196 | 0 | 0 | 0 | 196 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-10 | intake | submitted_date -> complete_date | source-business | inclusive | 265 | 0 | 0 | 0 | 265 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-10 | city_review | complete_date -> first_comment_date | source-business | inclusive | 265 | 0 | 0 | 0 | 265 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-10 | applicant_turn | first_comment_date -> resubmitted_date | source-business | inclusive | 265 | 0 | 0 | 0 | 265 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-10 | payment | fee_due_date -> paid_date | source-business | inclusive | 265 | 0 | 0 | 0 | 265 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-10 | issuance | paid_date -> issued_date | source-business | inclusive | 265 | 0 | 0 | 0 | 265 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-10 | total | submitted_date -> issued_date | source-business | inclusive | 265 | 265 | 0 | 0 | 0 | 5 | 8 | 19 | 2 | 26.42 |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-10 | total | submitted_date -> issued_date | source-business | payment-removed | 265 | 0 | 0 | 0 | 265 |  |  |  | 2 |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-10 | city_only | submitted_date -> issued_date | source-business | inclusive | 265 | 0 | 0 | 0 | 265 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-11 | intake | submitted_date -> complete_date | source-business | inclusive | 203 | 0 | 0 | 0 | 203 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-11 | city_review | complete_date -> first_comment_date | source-business | inclusive | 203 | 0 | 0 | 0 | 203 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-11 | applicant_turn | first_comment_date -> resubmitted_date | source-business | inclusive | 203 | 0 | 0 | 0 | 203 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-11 | payment | fee_due_date -> paid_date | source-business | inclusive | 203 | 0 | 0 | 0 | 203 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-11 | issuance | paid_date -> issued_date | source-business | inclusive | 203 | 0 | 0 | 0 | 203 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-11 | total | submitted_date -> issued_date | source-business | inclusive | 203 | 203 | 0 | 0 | 0 | 3 | 5 | 11 | 2 | 45.32 |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-11 | total | submitted_date -> issued_date | source-business | payment-removed | 203 | 0 | 0 | 0 | 203 |  |  |  | 2 |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-11 | city_only | submitted_date -> issued_date | source-business | inclusive | 203 | 0 | 0 | 0 | 203 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-12 | intake | submitted_date -> complete_date | source-business | inclusive | 30 | 0 | 0 | 0 | 30 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-12 | city_review | complete_date -> first_comment_date | source-business | inclusive | 30 | 0 | 0 | 0 | 30 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-12 | applicant_turn | first_comment_date -> resubmitted_date | source-business | inclusive | 30 | 0 | 0 | 0 | 30 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-12 | payment | fee_due_date -> paid_date | source-business | inclusive | 30 | 0 | 0 | 0 | 30 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-12 | issuance | paid_date -> issued_date | source-business | inclusive | 30 | 0 | 0 | 0 | 30 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-12 | total | submitted_date -> issued_date | source-business | inclusive | 30 | 30 | 0 | 0 | 0 | 2 | 6 | 12.5 | 2 | 63.33 |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-12 | total | submitted_date -> issued_date | source-business | payment-removed | 30 | 0 | 0 | 0 | 30 |  |  |  | 2 |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | 2026-12 | city_only | submitted_date -> issued_date | source-business | inclusive | 30 | 0 | 0 | 0 | 30 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | unassigned | intake | submitted_date -> complete_date | source-business | inclusive | 374 | 0 | 0 | 0 | 374 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | unassigned | city_review | complete_date -> first_comment_date | source-business | inclusive | 374 | 0 | 0 | 0 | 374 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | unassigned | applicant_turn | first_comment_date -> resubmitted_date | source-business | inclusive | 374 | 0 | 0 | 0 | 374 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | unassigned | payment | fee_due_date -> paid_date | source-business | inclusive | 374 | 0 | 0 | 0 | 374 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | unassigned | issuance | paid_date -> issued_date | source-business | inclusive | 374 | 0 | 0 | 0 | 374 |  |  |  |  |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | unassigned | total | submitted_date -> issued_date | source-business | inclusive | 374 | 0 | 0 | 0 | 374 |  |  |  | 2 |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | unassigned | total | submitted_date -> issued_date | source-business | payment-removed | 374 | 0 | 0 | 0 | 374 |  |  |  | 2 |  |
| tyz3-vt28 | permit | doors-siding-windows-permit | building-permit |  | unassigned | city_only | submitted_date -> issued_date | source-business | inclusive | 374 | 0 | 0 | 0 | 374 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-non-addressed | electrical-permit |  | 2026-09 | intake | submitted_date -> complete_date | source-business | inclusive | 2 | 0 | 0 | 0 | 2 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-non-addressed | electrical-permit |  | 2026-09 | city_review | complete_date -> first_comment_date | source-business | inclusive | 2 | 0 | 0 | 0 | 2 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-non-addressed | electrical-permit |  | 2026-09 | applicant_turn | first_comment_date -> resubmitted_date | source-business | inclusive | 2 | 0 | 0 | 0 | 2 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-non-addressed | electrical-permit |  | 2026-09 | payment | fee_due_date -> paid_date | source-business | inclusive | 2 | 0 | 0 | 0 | 2 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-non-addressed | electrical-permit |  | 2026-09 | issuance | paid_date -> issued_date | source-business | inclusive | 2 | 0 | 0 | 0 | 2 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-non-addressed | electrical-permit |  | 2026-09 | total | submitted_date -> issued_date | source-business | inclusive | 2 | 2 | 0 | 0 | 0 | 3 | 4 | 4.6 | 2 | 50 |
| tyz3-vt28 | permit | electrical-permit-non-addressed | electrical-permit |  | 2026-09 | total | submitted_date -> issued_date | source-business | payment-removed | 2 | 0 | 0 | 0 | 2 |  |  |  | 2 |  |
| tyz3-vt28 | permit | electrical-permit-non-addressed | electrical-permit |  | 2026-09 | city_only | submitted_date -> issued_date | source-business | inclusive | 2 | 0 | 0 | 0 | 2 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-non-addressed | electrical-permit |  | 2026-10 | intake | submitted_date -> complete_date | source-business | inclusive | 1 | 0 | 0 | 0 | 1 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-non-addressed | electrical-permit |  | 2026-10 | city_review | complete_date -> first_comment_date | source-business | inclusive | 1 | 0 | 0 | 0 | 1 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-non-addressed | electrical-permit |  | 2026-10 | applicant_turn | first_comment_date -> resubmitted_date | source-business | inclusive | 1 | 0 | 0 | 0 | 1 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-non-addressed | electrical-permit |  | 2026-10 | payment | fee_due_date -> paid_date | source-business | inclusive | 1 | 0 | 0 | 0 | 1 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-non-addressed | electrical-permit |  | 2026-10 | issuance | paid_date -> issued_date | source-business | inclusive | 1 | 0 | 0 | 0 | 1 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-non-addressed | electrical-permit |  | 2026-10 | total | submitted_date -> issued_date | source-business | inclusive | 1 | 1 | 0 | 0 | 0 | 1 | 1 | 1 | 2 | 100 |
| tyz3-vt28 | permit | electrical-permit-non-addressed | electrical-permit |  | 2026-10 | total | submitted_date -> issued_date | source-business | payment-removed | 1 | 0 | 0 | 0 | 1 |  |  |  | 2 |  |
| tyz3-vt28 | permit | electrical-permit-non-addressed | electrical-permit |  | 2026-10 | city_only | submitted_date -> issued_date | source-business | inclusive | 1 | 0 | 0 | 0 | 1 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-non-addressed | electrical-permit |  | 2026-11 | intake | submitted_date -> complete_date | source-business | inclusive | 1 | 0 | 0 | 0 | 1 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-non-addressed | electrical-permit |  | 2026-11 | city_review | complete_date -> first_comment_date | source-business | inclusive | 1 | 0 | 0 | 0 | 1 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-non-addressed | electrical-permit |  | 2026-11 | applicant_turn | first_comment_date -> resubmitted_date | source-business | inclusive | 1 | 0 | 0 | 0 | 1 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-non-addressed | electrical-permit |  | 2026-11 | payment | fee_due_date -> paid_date | source-business | inclusive | 1 | 0 | 0 | 0 | 1 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-non-addressed | electrical-permit |  | 2026-11 | issuance | paid_date -> issued_date | source-business | inclusive | 1 | 0 | 0 | 0 | 1 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-non-addressed | electrical-permit |  | 2026-11 | total | submitted_date -> issued_date | source-business | inclusive | 1 | 1 | 0 | 0 | 0 | 1 | 1 | 1 | 2 | 100 |
| tyz3-vt28 | permit | electrical-permit-non-addressed | electrical-permit |  | 2026-11 | total | submitted_date -> issued_date | source-business | payment-removed | 1 | 0 | 0 | 0 | 1 |  |  |  | 2 |  |
| tyz3-vt28 | permit | electrical-permit-non-addressed | electrical-permit |  | 2026-11 | city_only | submitted_date -> issued_date | source-business | inclusive | 1 | 0 | 0 | 0 | 1 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-non-addressed | electrical-permit |  | unassigned | intake | submitted_date -> complete_date | source-business | inclusive | 4 | 0 | 0 | 0 | 4 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-non-addressed | electrical-permit |  | unassigned | city_review | complete_date -> first_comment_date | source-business | inclusive | 4 | 0 | 0 | 0 | 4 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-non-addressed | electrical-permit |  | unassigned | applicant_turn | first_comment_date -> resubmitted_date | source-business | inclusive | 4 | 0 | 0 | 0 | 4 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-non-addressed | electrical-permit |  | unassigned | payment | fee_due_date -> paid_date | source-business | inclusive | 4 | 0 | 0 | 0 | 4 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-non-addressed | electrical-permit |  | unassigned | issuance | paid_date -> issued_date | source-business | inclusive | 4 | 0 | 0 | 0 | 4 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-non-addressed | electrical-permit |  | unassigned | total | submitted_date -> issued_date | source-business | inclusive | 4 | 0 | 0 | 0 | 4 |  |  |  | 2 |  |
| tyz3-vt28 | permit | electrical-permit-non-addressed | electrical-permit |  | unassigned | total | submitted_date -> issued_date | source-business | payment-removed | 4 | 0 | 0 | 0 | 4 |  |  |  | 2 |  |
| tyz3-vt28 | permit | electrical-permit-non-addressed | electrical-permit |  | unassigned | city_only | submitted_date -> issued_date | source-business | inclusive | 4 | 0 | 0 | 0 | 4 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-standard | electrical-permit |  | 2026-07 | intake | submitted_date -> complete_date | source-business | inclusive | 2 | 0 | 0 | 0 | 2 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-standard | electrical-permit |  | 2026-07 | city_review | complete_date -> first_comment_date | source-business | inclusive | 2 | 0 | 0 | 0 | 2 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-standard | electrical-permit |  | 2026-07 | applicant_turn | first_comment_date -> resubmitted_date | source-business | inclusive | 2 | 0 | 0 | 0 | 2 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-standard | electrical-permit |  | 2026-07 | payment | fee_due_date -> paid_date | source-business | inclusive | 2 | 0 | 0 | 0 | 2 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-standard | electrical-permit |  | 2026-07 | issuance | paid_date -> issued_date | source-business | inclusive | 2 | 0 | 0 | 0 | 2 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-standard | electrical-permit |  | 2026-07 | total | submitted_date -> issued_date | source-business | inclusive | 2 | 2 | 0 | 0 | 0 | 3.5 | 4.75 | 5.5 | 2 | 50 |
| tyz3-vt28 | permit | electrical-permit-standard | electrical-permit |  | 2026-07 | total | submitted_date -> issued_date | source-business | payment-removed | 2 | 0 | 0 | 0 | 2 |  |  |  | 2 |  |
| tyz3-vt28 | permit | electrical-permit-standard | electrical-permit |  | 2026-07 | city_only | submitted_date -> issued_date | source-business | inclusive | 2 | 0 | 0 | 0 | 2 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-standard | electrical-permit |  | 2026-08 | intake | submitted_date -> complete_date | source-business | inclusive | 4 | 0 | 0 | 0 | 4 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-standard | electrical-permit |  | 2026-08 | city_review | complete_date -> first_comment_date | source-business | inclusive | 4 | 0 | 0 | 0 | 4 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-standard | electrical-permit |  | 2026-08 | applicant_turn | first_comment_date -> resubmitted_date | source-business | inclusive | 4 | 0 | 0 | 0 | 4 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-standard | electrical-permit |  | 2026-08 | payment | fee_due_date -> paid_date | source-business | inclusive | 4 | 0 | 0 | 0 | 4 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-standard | electrical-permit |  | 2026-08 | issuance | paid_date -> issued_date | source-business | inclusive | 4 | 0 | 0 | 0 | 4 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-standard | electrical-permit |  | 2026-08 | total | submitted_date -> issued_date | source-business | inclusive | 4 | 4 | 0 | 0 | 0 | 1 | 1 | 1 | 2 | 100 |
| tyz3-vt28 | permit | electrical-permit-standard | electrical-permit |  | 2026-08 | total | submitted_date -> issued_date | source-business | payment-removed | 4 | 0 | 0 | 0 | 4 |  |  |  | 2 |  |
| tyz3-vt28 | permit | electrical-permit-standard | electrical-permit |  | 2026-08 | city_only | submitted_date -> issued_date | source-business | inclusive | 4 | 0 | 0 | 0 | 4 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-standard | electrical-permit |  | 2026-09 | intake | submitted_date -> complete_date | source-business | inclusive | 625 | 0 | 0 | 0 | 625 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-standard | electrical-permit |  | 2026-09 | city_review | complete_date -> first_comment_date | source-business | inclusive | 625 | 0 | 0 | 0 | 625 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-standard | electrical-permit |  | 2026-09 | applicant_turn | first_comment_date -> resubmitted_date | source-business | inclusive | 625 | 0 | 0 | 0 | 625 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-standard | electrical-permit |  | 2026-09 | payment | fee_due_date -> paid_date | source-business | inclusive | 625 | 0 | 0 | 0 | 625 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-standard | electrical-permit |  | 2026-09 | issuance | paid_date -> issued_date | source-business | inclusive | 625 | 0 | 0 | 0 | 625 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-standard | electrical-permit |  | 2026-09 | total | submitted_date -> issued_date | source-business | inclusive | 625 | 625 | 0 | 0 | 0 | 1 | 3 | 4 | 2 | 68.16 |
| tyz3-vt28 | permit | electrical-permit-standard | electrical-permit |  | 2026-09 | total | submitted_date -> issued_date | source-business | payment-removed | 625 | 0 | 0 | 0 | 625 |  |  |  | 2 |  |
| tyz3-vt28 | permit | electrical-permit-standard | electrical-permit |  | 2026-09 | city_only | submitted_date -> issued_date | source-business | inclusive | 625 | 0 | 0 | 0 | 625 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-standard | electrical-permit |  | 2026-10 | intake | submitted_date -> complete_date | source-business | inclusive | 1313 | 0 | 0 | 0 | 1313 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-standard | electrical-permit |  | 2026-10 | city_review | complete_date -> first_comment_date | source-business | inclusive | 1313 | 0 | 0 | 0 | 1313 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-standard | electrical-permit |  | 2026-10 | applicant_turn | first_comment_date -> resubmitted_date | source-business | inclusive | 1313 | 0 | 0 | 0 | 1313 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-standard | electrical-permit |  | 2026-10 | payment | fee_due_date -> paid_date | source-business | inclusive | 1313 | 0 | 0 | 0 | 1313 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-standard | electrical-permit |  | 2026-10 | issuance | paid_date -> issued_date | source-business | inclusive | 1313 | 0 | 0 | 0 | 1313 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-standard | electrical-permit |  | 2026-10 | total | submitted_date -> issued_date | source-business | inclusive | 1313 | 1313 | 0 | 0 | 0 | 1 | 2 | 4 | 2 | 82.18 |
| tyz3-vt28 | permit | electrical-permit-standard | electrical-permit |  | 2026-10 | total | submitted_date -> issued_date | source-business | payment-removed | 1313 | 0 | 0 | 0 | 1313 |  |  |  | 2 |  |
| tyz3-vt28 | permit | electrical-permit-standard | electrical-permit |  | 2026-10 | city_only | submitted_date -> issued_date | source-business | inclusive | 1313 | 0 | 0 | 0 | 1313 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-standard | electrical-permit |  | 2026-11 | intake | submitted_date -> complete_date | source-business | inclusive | 1014 | 0 | 0 | 0 | 1014 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-standard | electrical-permit |  | 2026-11 | city_review | complete_date -> first_comment_date | source-business | inclusive | 1014 | 0 | 0 | 0 | 1014 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-standard | electrical-permit |  | 2026-11 | applicant_turn | first_comment_date -> resubmitted_date | source-business | inclusive | 1014 | 0 | 0 | 0 | 1014 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-standard | electrical-permit |  | 2026-11 | payment | fee_due_date -> paid_date | source-business | inclusive | 1014 | 0 | 0 | 0 | 1014 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-standard | electrical-permit |  | 2026-11 | issuance | paid_date -> issued_date | source-business | inclusive | 1014 | 0 | 0 | 0 | 1014 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-standard | electrical-permit |  | 2026-11 | total | submitted_date -> issued_date | source-business | inclusive | 1014 | 1014 | 0 | 0 | 0 | 1 | 2 | 4 | 2 | 85.5 |
| tyz3-vt28 | permit | electrical-permit-standard | electrical-permit |  | 2026-11 | total | submitted_date -> issued_date | source-business | payment-removed | 1014 | 0 | 0 | 0 | 1014 |  |  |  | 2 |  |
| tyz3-vt28 | permit | electrical-permit-standard | electrical-permit |  | 2026-11 | city_only | submitted_date -> issued_date | source-business | inclusive | 1014 | 0 | 0 | 0 | 1014 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-standard | electrical-permit |  | 2026-12 | intake | submitted_date -> complete_date | source-business | inclusive | 190 | 0 | 0 | 0 | 190 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-standard | electrical-permit |  | 2026-12 | city_review | complete_date -> first_comment_date | source-business | inclusive | 190 | 0 | 0 | 0 | 190 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-standard | electrical-permit |  | 2026-12 | applicant_turn | first_comment_date -> resubmitted_date | source-business | inclusive | 190 | 0 | 0 | 0 | 190 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-standard | electrical-permit |  | 2026-12 | payment | fee_due_date -> paid_date | source-business | inclusive | 190 | 0 | 0 | 0 | 190 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-standard | electrical-permit |  | 2026-12 | issuance | paid_date -> issued_date | source-business | inclusive | 190 | 0 | 0 | 0 | 190 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-standard | electrical-permit |  | 2026-12 | total | submitted_date -> issued_date | source-business | inclusive | 190 | 190 | 0 | 0 | 0 | 1 | 1 | 3.1 | 2 | 87.37 |
| tyz3-vt28 | permit | electrical-permit-standard | electrical-permit |  | 2026-12 | total | submitted_date -> issued_date | source-business | payment-removed | 190 | 0 | 0 | 0 | 190 |  |  |  | 2 |  |
| tyz3-vt28 | permit | electrical-permit-standard | electrical-permit |  | 2026-12 | city_only | submitted_date -> issued_date | source-business | inclusive | 190 | 0 | 0 | 0 | 190 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-standard | electrical-permit |  | unassigned | intake | submitted_date -> complete_date | source-business | inclusive | 423 | 0 | 0 | 0 | 423 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-standard | electrical-permit |  | unassigned | city_review | complete_date -> first_comment_date | source-business | inclusive | 423 | 0 | 0 | 0 | 423 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-standard | electrical-permit |  | unassigned | applicant_turn | first_comment_date -> resubmitted_date | source-business | inclusive | 423 | 0 | 0 | 0 | 423 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-standard | electrical-permit |  | unassigned | payment | fee_due_date -> paid_date | source-business | inclusive | 423 | 0 | 0 | 0 | 423 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-standard | electrical-permit |  | unassigned | issuance | paid_date -> issued_date | source-business | inclusive | 423 | 0 | 0 | 0 | 423 |  |  |  |  |  |
| tyz3-vt28 | permit | electrical-permit-standard | electrical-permit |  | unassigned | total | submitted_date -> issued_date | source-business | inclusive | 423 | 0 | 0 | 0 | 423 |  |  |  | 2 |  |
| tyz3-vt28 | permit | electrical-permit-standard | electrical-permit |  | unassigned | total | submitted_date -> issued_date | source-business | payment-removed | 423 | 0 | 0 | 0 | 423 |  |  |  | 2 |  |
| tyz3-vt28 | permit | electrical-permit-standard | electrical-permit |  | unassigned | city_only | submitted_date -> issued_date | source-business | inclusive | 423 | 0 | 0 | 0 | 423 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-02 | intake | submitted_date -> complete_date | source-business | inclusive | 20 | 0 | 0 | 0 | 20 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-02 | city_review | complete_date -> first_comment_date | source-business | inclusive | 20 | 0 | 0 | 0 | 20 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-02 | applicant_turn | first_comment_date -> resubmitted_date | source-business | inclusive | 20 | 0 | 0 | 0 | 20 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-02 | payment | fee_due_date -> paid_date | source-business | inclusive | 20 | 0 | 0 | 0 | 20 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-02 | issuance | paid_date -> issued_date | source-business | inclusive | 20 | 0 | 0 | 0 | 20 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-02 | total | submitted_date -> issued_date | source-business | inclusive | 20 | 20 | 0 | 0 | 0 | 3 | 4 | 6 | 2 | 30 |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-02 | total | submitted_date -> issued_date | source-business | payment-removed | 20 | 0 | 0 | 0 | 20 |  |  |  | 2 |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-02 | city_only | submitted_date -> issued_date | source-business | inclusive | 20 | 0 | 0 | 0 | 20 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-03 | intake | submitted_date -> complete_date | source-business | inclusive | 116 | 0 | 0 | 0 | 116 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-03 | city_review | complete_date -> first_comment_date | source-business | inclusive | 116 | 0 | 0 | 0 | 116 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-03 | applicant_turn | first_comment_date -> resubmitted_date | source-business | inclusive | 116 | 0 | 0 | 0 | 116 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-03 | payment | fee_due_date -> paid_date | source-business | inclusive | 116 | 0 | 0 | 0 | 116 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-03 | issuance | paid_date -> issued_date | source-business | inclusive | 116 | 0 | 0 | 0 | 116 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-03 | total | submitted_date -> issued_date | source-business | inclusive | 116 | 116 | 0 | 0 | 0 | 6 | 10 | 16 | 2 | 5.17 |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-03 | total | submitted_date -> issued_date | source-business | payment-removed | 116 | 0 | 0 | 0 | 116 |  |  |  | 2 |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-03 | city_only | submitted_date -> issued_date | source-business | inclusive | 116 | 0 | 0 | 0 | 116 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-04 | intake | submitted_date -> complete_date | source-business | inclusive | 124 | 0 | 0 | 0 | 124 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-04 | city_review | complete_date -> first_comment_date | source-business | inclusive | 124 | 0 | 0 | 0 | 124 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-04 | applicant_turn | first_comment_date -> resubmitted_date | source-business | inclusive | 124 | 0 | 0 | 0 | 124 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-04 | payment | fee_due_date -> paid_date | source-business | inclusive | 124 | 0 | 0 | 0 | 124 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-04 | issuance | paid_date -> issued_date | source-business | inclusive | 124 | 0 | 0 | 0 | 124 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-04 | total | submitted_date -> issued_date | source-business | inclusive | 124 | 124 | 0 | 0 | 0 | 8 | 14 | 29.5 | 2 | 7.26 |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-04 | total | submitted_date -> issued_date | source-business | payment-removed | 124 | 0 | 0 | 0 | 124 |  |  |  | 2 |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-04 | city_only | submitted_date -> issued_date | source-business | inclusive | 124 | 0 | 0 | 0 | 124 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-05 | intake | submitted_date -> complete_date | source-business | inclusive | 103 | 0 | 0 | 0 | 103 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-05 | city_review | complete_date -> first_comment_date | source-business | inclusive | 103 | 0 | 0 | 0 | 103 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-05 | applicant_turn | first_comment_date -> resubmitted_date | source-business | inclusive | 103 | 0 | 0 | 0 | 103 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-05 | payment | fee_due_date -> paid_date | source-business | inclusive | 103 | 0 | 0 | 0 | 103 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-05 | issuance | paid_date -> issued_date | source-business | inclusive | 103 | 0 | 0 | 0 | 103 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-05 | total | submitted_date -> issued_date | source-business | inclusive | 103 | 103 | 0 | 0 | 0 | 7 | 11.5 | 22.8 | 2 | 5.83 |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-05 | total | submitted_date -> issued_date | source-business | payment-removed | 103 | 0 | 0 | 0 | 103 |  |  |  | 2 |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-05 | city_only | submitted_date -> issued_date | source-business | inclusive | 103 | 0 | 0 | 0 | 103 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-06 | intake | submitted_date -> complete_date | source-business | inclusive | 162 | 0 | 0 | 0 | 162 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-06 | city_review | complete_date -> first_comment_date | source-business | inclusive | 162 | 0 | 0 | 0 | 162 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-06 | applicant_turn | first_comment_date -> resubmitted_date | source-business | inclusive | 162 | 0 | 0 | 0 | 162 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-06 | payment | fee_due_date -> paid_date | source-business | inclusive | 162 | 0 | 0 | 0 | 162 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-06 | issuance | paid_date -> issued_date | source-business | inclusive | 162 | 0 | 0 | 0 | 162 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-06 | total | submitted_date -> issued_date | source-business | inclusive | 162 | 162 | 0 | 0 | 0 | 11.5 | 22 | 44.8 | 2 | 0.62 |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-06 | total | submitted_date -> issued_date | source-business | payment-removed | 162 | 0 | 0 | 0 | 162 |  |  |  | 2 |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-06 | city_only | submitted_date -> issued_date | source-business | inclusive | 162 | 0 | 0 | 0 | 162 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-07 | intake | submitted_date -> complete_date | source-business | inclusive | 161 | 0 | 0 | 0 | 161 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-07 | city_review | complete_date -> first_comment_date | source-business | inclusive | 161 | 0 | 0 | 0 | 161 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-07 | applicant_turn | first_comment_date -> resubmitted_date | source-business | inclusive | 161 | 0 | 0 | 0 | 161 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-07 | payment | fee_due_date -> paid_date | source-business | inclusive | 161 | 0 | 0 | 0 | 161 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-07 | issuance | paid_date -> issued_date | source-business | inclusive | 161 | 0 | 0 | 0 | 161 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-07 | total | submitted_date -> issued_date | source-business | inclusive | 161 | 161 | 0 | 0 | 0 | 9 | 16 | 38 | 2 | 7.45 |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-07 | total | submitted_date -> issued_date | source-business | payment-removed | 161 | 0 | 0 | 0 | 161 |  |  |  | 2 |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-07 | city_only | submitted_date -> issued_date | source-business | inclusive | 161 | 0 | 0 | 0 | 161 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-08 | intake | submitted_date -> complete_date | source-business | inclusive | 140 | 0 | 0 | 0 | 140 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-08 | city_review | complete_date -> first_comment_date | source-business | inclusive | 140 | 0 | 0 | 0 | 140 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-08 | applicant_turn | first_comment_date -> resubmitted_date | source-business | inclusive | 140 | 0 | 0 | 0 | 140 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-08 | payment | fee_due_date -> paid_date | source-business | inclusive | 140 | 0 | 0 | 0 | 140 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-08 | issuance | paid_date -> issued_date | source-business | inclusive | 140 | 0 | 0 | 0 | 140 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-08 | total | submitted_date -> issued_date | source-business | inclusive | 140 | 140 | 0 | 0 | 0 | 4 | 16.25 | 44.1 | 2 | 12.86 |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-08 | total | submitted_date -> issued_date | source-business | payment-removed | 140 | 0 | 0 | 0 | 140 |  |  |  | 2 |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-08 | city_only | submitted_date -> issued_date | source-business | inclusive | 140 | 0 | 0 | 0 | 140 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-09 | intake | submitted_date -> complete_date | source-business | inclusive | 113 | 0 | 0 | 0 | 113 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-09 | city_review | complete_date -> first_comment_date | source-business | inclusive | 113 | 0 | 0 | 0 | 113 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-09 | applicant_turn | first_comment_date -> resubmitted_date | source-business | inclusive | 113 | 0 | 0 | 0 | 113 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-09 | payment | fee_due_date -> paid_date | source-business | inclusive | 113 | 0 | 0 | 0 | 113 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-09 | issuance | paid_date -> issued_date | source-business | inclusive | 113 | 0 | 0 | 0 | 113 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-09 | total | submitted_date -> issued_date | source-business | inclusive | 113 | 113 | 0 | 0 | 0 | 11 | 22 | 53 | 2 | 4.42 |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-09 | total | submitted_date -> issued_date | source-business | payment-removed | 113 | 0 | 0 | 0 | 113 |  |  |  | 2 |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-09 | city_only | submitted_date -> issued_date | source-business | inclusive | 113 | 0 | 0 | 0 | 113 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-10 | intake | submitted_date -> complete_date | source-business | inclusive | 158 | 0 | 0 | 0 | 158 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-10 | city_review | complete_date -> first_comment_date | source-business | inclusive | 158 | 0 | 0 | 0 | 158 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-10 | applicant_turn | first_comment_date -> resubmitted_date | source-business | inclusive | 158 | 0 | 0 | 0 | 158 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-10 | payment | fee_due_date -> paid_date | source-business | inclusive | 158 | 0 | 0 | 0 | 158 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-10 | issuance | paid_date -> issued_date | source-business | inclusive | 158 | 0 | 0 | 0 | 158 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-10 | total | submitted_date -> issued_date | source-business | inclusive | 158 | 158 | 0 | 0 | 0 | 10 | 19.75 | 41.9 | 2 | 3.8 |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-10 | total | submitted_date -> issued_date | source-business | payment-removed | 158 | 0 | 0 | 0 | 158 |  |  |  | 2 |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-10 | city_only | submitted_date -> issued_date | source-business | inclusive | 158 | 0 | 0 | 0 | 158 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-11 | intake | submitted_date -> complete_date | source-business | inclusive | 129 | 0 | 0 | 0 | 129 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-11 | city_review | complete_date -> first_comment_date | source-business | inclusive | 129 | 0 | 0 | 0 | 129 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-11 | applicant_turn | first_comment_date -> resubmitted_date | source-business | inclusive | 129 | 0 | 0 | 0 | 129 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-11 | payment | fee_due_date -> paid_date | source-business | inclusive | 129 | 0 | 0 | 0 | 129 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-11 | issuance | paid_date -> issued_date | source-business | inclusive | 129 | 0 | 0 | 0 | 129 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-11 | total | submitted_date -> issued_date | source-business | inclusive | 129 | 129 | 0 | 0 | 0 | 8 | 16 | 33 | 2 | 1.55 |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-11 | total | submitted_date -> issued_date | source-business | payment-removed | 129 | 0 | 0 | 0 | 129 |  |  |  | 2 |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-11 | city_only | submitted_date -> issued_date | source-business | inclusive | 129 | 0 | 0 | 0 | 129 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-12 | intake | submitted_date -> complete_date | source-business | inclusive | 17 | 0 | 0 | 0 | 17 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-12 | city_review | complete_date -> first_comment_date | source-business | inclusive | 17 | 0 | 0 | 0 | 17 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-12 | applicant_turn | first_comment_date -> resubmitted_date | source-business | inclusive | 17 | 0 | 0 | 0 | 17 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-12 | payment | fee_due_date -> paid_date | source-business | inclusive | 17 | 0 | 0 | 0 | 17 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-12 | issuance | paid_date -> issued_date | source-business | inclusive | 17 | 0 | 0 | 0 | 17 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-12 | total | submitted_date -> issued_date | source-business | inclusive | 17 | 17 | 0 | 0 | 0 | 15 | 27 | 59.6 | 2 | 0 |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-12 | total | submitted_date -> issued_date | source-business | payment-removed | 17 | 0 | 0 | 0 | 17 |  |  |  | 2 |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | 2026-12 | city_only | submitted_date -> issued_date | source-business | inclusive | 17 | 0 | 0 | 0 | 17 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | unassigned | intake | submitted_date -> complete_date | source-business | inclusive | 275 | 0 | 0 | 0 | 275 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | unassigned | city_review | complete_date -> first_comment_date | source-business | inclusive | 275 | 0 | 0 | 0 | 275 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | unassigned | applicant_turn | first_comment_date -> resubmitted_date | source-business | inclusive | 275 | 0 | 0 | 0 | 275 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | unassigned | payment | fee_due_date -> paid_date | source-business | inclusive | 275 | 0 | 0 | 0 | 275 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | unassigned | issuance | paid_date -> issued_date | source-business | inclusive | 275 | 0 | 0 | 0 | 275 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | unassigned | total | submitted_date -> issued_date | source-business | inclusive | 275 | 0 | 0 | 0 | 275 |  |  |  | 2 |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | unassigned | total | submitted_date -> issued_date | source-business | payment-removed | 275 | 0 | 0 | 0 | 275 |  |  |  | 2 |  |
| tyz3-vt28 | permit | fire-alarm-permit | fire-permit |  | unassigned | city_only | submitted_date -> issued_date | source-business | inclusive | 275 | 0 | 0 | 0 | 275 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-02 | intake | submitted_date -> complete_date | source-business | inclusive | 5 | 0 | 0 | 0 | 5 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-02 | city_review | complete_date -> first_comment_date | source-business | inclusive | 5 | 0 | 0 | 0 | 5 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-02 | applicant_turn | first_comment_date -> resubmitted_date | source-business | inclusive | 5 | 0 | 0 | 0 | 5 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-02 | payment | fee_due_date -> paid_date | source-business | inclusive | 5 | 0 | 0 | 0 | 5 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-02 | issuance | paid_date -> issued_date | source-business | inclusive | 5 | 0 | 0 | 0 | 5 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-02 | total | submitted_date -> issued_date | source-business | inclusive | 5 | 5 | 0 | 0 | 0 | 5 | 5 | 5 | 2 | 0 |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-02 | total | submitted_date -> issued_date | source-business | payment-removed | 5 | 0 | 0 | 0 | 5 |  |  |  | 2 |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-02 | city_only | submitted_date -> issued_date | source-business | inclusive | 5 | 0 | 0 | 0 | 5 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-03 | intake | submitted_date -> complete_date | source-business | inclusive | 71 | 0 | 0 | 0 | 71 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-03 | city_review | complete_date -> first_comment_date | source-business | inclusive | 71 | 0 | 0 | 0 | 71 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-03 | applicant_turn | first_comment_date -> resubmitted_date | source-business | inclusive | 71 | 0 | 0 | 0 | 71 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-03 | payment | fee_due_date -> paid_date | source-business | inclusive | 71 | 0 | 0 | 0 | 71 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-03 | issuance | paid_date -> issued_date | source-business | inclusive | 71 | 0 | 0 | 0 | 71 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-03 | total | submitted_date -> issued_date | source-business | inclusive | 71 | 71 | 0 | 0 | 0 | 6 | 9 | 13 | 2 | 4.23 |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-03 | total | submitted_date -> issued_date | source-business | payment-removed | 71 | 0 | 0 | 0 | 71 |  |  |  | 2 |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-03 | city_only | submitted_date -> issued_date | source-business | inclusive | 71 | 0 | 0 | 0 | 71 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-04 | intake | submitted_date -> complete_date | source-business | inclusive | 63 | 0 | 0 | 0 | 63 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-04 | city_review | complete_date -> first_comment_date | source-business | inclusive | 63 | 0 | 0 | 0 | 63 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-04 | applicant_turn | first_comment_date -> resubmitted_date | source-business | inclusive | 63 | 0 | 0 | 0 | 63 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-04 | payment | fee_due_date -> paid_date | source-business | inclusive | 63 | 0 | 0 | 0 | 63 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-04 | issuance | paid_date -> issued_date | source-business | inclusive | 63 | 0 | 0 | 0 | 63 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-04 | total | submitted_date -> issued_date | source-business | inclusive | 63 | 63 | 0 | 0 | 0 | 7 | 10 | 18.8 | 2 | 1.59 |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-04 | total | submitted_date -> issued_date | source-business | payment-removed | 63 | 0 | 0 | 0 | 63 |  |  |  | 2 |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-04 | city_only | submitted_date -> issued_date | source-business | inclusive | 63 | 0 | 0 | 0 | 63 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-05 | intake | submitted_date -> complete_date | source-business | inclusive | 87 | 0 | 0 | 0 | 87 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-05 | city_review | complete_date -> first_comment_date | source-business | inclusive | 87 | 0 | 0 | 0 | 87 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-05 | applicant_turn | first_comment_date -> resubmitted_date | source-business | inclusive | 87 | 0 | 0 | 0 | 87 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-05 | payment | fee_due_date -> paid_date | source-business | inclusive | 87 | 0 | 0 | 0 | 87 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-05 | issuance | paid_date -> issued_date | source-business | inclusive | 87 | 0 | 0 | 0 | 87 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-05 | total | submitted_date -> issued_date | source-business | inclusive | 87 | 87 | 0 | 0 | 0 | 10 | 18 | 31 | 2 | 0 |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-05 | total | submitted_date -> issued_date | source-business | payment-removed | 87 | 0 | 0 | 0 | 87 |  |  |  | 2 |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-05 | city_only | submitted_date -> issued_date | source-business | inclusive | 87 | 0 | 0 | 0 | 87 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-06 | intake | submitted_date -> complete_date | source-business | inclusive | 101 | 0 | 0 | 0 | 101 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-06 | city_review | complete_date -> first_comment_date | source-business | inclusive | 101 | 0 | 0 | 0 | 101 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-06 | applicant_turn | first_comment_date -> resubmitted_date | source-business | inclusive | 101 | 0 | 0 | 0 | 101 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-06 | payment | fee_due_date -> paid_date | source-business | inclusive | 101 | 0 | 0 | 0 | 101 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-06 | issuance | paid_date -> issued_date | source-business | inclusive | 101 | 0 | 0 | 0 | 101 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-06 | total | submitted_date -> issued_date | source-business | inclusive | 101 | 101 | 0 | 0 | 0 | 11 | 30 | 40 | 2 | 0 |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-06 | total | submitted_date -> issued_date | source-business | payment-removed | 101 | 0 | 0 | 0 | 101 |  |  |  | 2 |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-06 | city_only | submitted_date -> issued_date | source-business | inclusive | 101 | 0 | 0 | 0 | 101 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-07 | intake | submitted_date -> complete_date | source-business | inclusive | 99 | 0 | 0 | 0 | 99 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-07 | city_review | complete_date -> first_comment_date | source-business | inclusive | 99 | 0 | 0 | 0 | 99 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-07 | applicant_turn | first_comment_date -> resubmitted_date | source-business | inclusive | 99 | 0 | 0 | 0 | 99 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-07 | payment | fee_due_date -> paid_date | source-business | inclusive | 99 | 0 | 0 | 0 | 99 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-07 | issuance | paid_date -> issued_date | source-business | inclusive | 99 | 0 | 0 | 0 | 99 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-07 | total | submitted_date -> issued_date | source-business | inclusive | 99 | 99 | 0 | 0 | 0 | 9 | 27.5 | 51 | 2 | 4.04 |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-07 | total | submitted_date -> issued_date | source-business | payment-removed | 99 | 0 | 0 | 0 | 99 |  |  |  | 2 |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-07 | city_only | submitted_date -> issued_date | source-business | inclusive | 99 | 0 | 0 | 0 | 99 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-08 | intake | submitted_date -> complete_date | source-business | inclusive | 95 | 0 | 0 | 0 | 95 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-08 | city_review | complete_date -> first_comment_date | source-business | inclusive | 95 | 0 | 0 | 0 | 95 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-08 | applicant_turn | first_comment_date -> resubmitted_date | source-business | inclusive | 95 | 0 | 0 | 0 | 95 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-08 | payment | fee_due_date -> paid_date | source-business | inclusive | 95 | 0 | 0 | 0 | 95 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-08 | issuance | paid_date -> issued_date | source-business | inclusive | 95 | 0 | 0 | 0 | 95 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-08 | total | submitted_date -> issued_date | source-business | inclusive | 95 | 95 | 0 | 0 | 0 | 6 | 14.5 | 34.8 | 2 | 8.42 |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-08 | total | submitted_date -> issued_date | source-business | payment-removed | 95 | 0 | 0 | 0 | 95 |  |  |  | 2 |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-08 | city_only | submitted_date -> issued_date | source-business | inclusive | 95 | 0 | 0 | 0 | 95 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-09 | intake | submitted_date -> complete_date | source-business | inclusive | 84 | 0 | 0 | 0 | 84 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-09 | city_review | complete_date -> first_comment_date | source-business | inclusive | 84 | 0 | 0 | 0 | 84 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-09 | applicant_turn | first_comment_date -> resubmitted_date | source-business | inclusive | 84 | 0 | 0 | 0 | 84 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-09 | payment | fee_due_date -> paid_date | source-business | inclusive | 84 | 0 | 0 | 0 | 84 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-09 | issuance | paid_date -> issued_date | source-business | inclusive | 84 | 0 | 0 | 0 | 84 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-09 | total | submitted_date -> issued_date | source-business | inclusive | 84 | 84 | 0 | 0 | 0 | 10 | 19.25 | 48.5 | 2 | 4.76 |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-09 | total | submitted_date -> issued_date | source-business | payment-removed | 84 | 0 | 0 | 0 | 84 |  |  |  | 2 |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-09 | city_only | submitted_date -> issued_date | source-business | inclusive | 84 | 0 | 0 | 0 | 84 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-10 | intake | submitted_date -> complete_date | source-business | inclusive | 99 | 0 | 0 | 0 | 99 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-10 | city_review | complete_date -> first_comment_date | source-business | inclusive | 99 | 0 | 0 | 0 | 99 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-10 | applicant_turn | first_comment_date -> resubmitted_date | source-business | inclusive | 99 | 0 | 0 | 0 | 99 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-10 | payment | fee_due_date -> paid_date | source-business | inclusive | 99 | 0 | 0 | 0 | 99 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-10 | issuance | paid_date -> issued_date | source-business | inclusive | 99 | 0 | 0 | 0 | 99 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-10 | total | submitted_date -> issued_date | source-business | inclusive | 99 | 99 | 0 | 0 | 0 | 11 | 17 | 24.8 | 2 | 2.02 |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-10 | total | submitted_date -> issued_date | source-business | payment-removed | 99 | 0 | 0 | 0 | 99 |  |  |  | 2 |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-10 | city_only | submitted_date -> issued_date | source-business | inclusive | 99 | 0 | 0 | 0 | 99 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-11 | intake | submitted_date -> complete_date | source-business | inclusive | 72 | 0 | 0 | 0 | 72 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-11 | city_review | complete_date -> first_comment_date | source-business | inclusive | 72 | 0 | 0 | 0 | 72 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-11 | applicant_turn | first_comment_date -> resubmitted_date | source-business | inclusive | 72 | 0 | 0 | 0 | 72 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-11 | payment | fee_due_date -> paid_date | source-business | inclusive | 72 | 0 | 0 | 0 | 72 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-11 | issuance | paid_date -> issued_date | source-business | inclusive | 72 | 0 | 0 | 0 | 72 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-11 | total | submitted_date -> issued_date | source-business | inclusive | 72 | 72 | 0 | 0 | 0 | 7 | 13 | 33.3 | 2 | 4.17 |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-11 | total | submitted_date -> issued_date | source-business | payment-removed | 72 | 0 | 0 | 0 | 72 |  |  |  | 2 |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-11 | city_only | submitted_date -> issued_date | source-business | inclusive | 72 | 0 | 0 | 0 | 72 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-12 | intake | submitted_date -> complete_date | source-business | inclusive | 13 | 0 | 0 | 0 | 13 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-12 | city_review | complete_date -> first_comment_date | source-business | inclusive | 13 | 0 | 0 | 0 | 13 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-12 | applicant_turn | first_comment_date -> resubmitted_date | source-business | inclusive | 13 | 0 | 0 | 0 | 13 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-12 | payment | fee_due_date -> paid_date | source-business | inclusive | 13 | 0 | 0 | 0 | 13 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-12 | issuance | paid_date -> issued_date | source-business | inclusive | 13 | 0 | 0 | 0 | 13 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-12 | total | submitted_date -> issued_date | source-business | inclusive | 13 | 13 | 0 | 0 | 0 | 17 | 31 | 35.4 | 2 | 0 |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-12 | total | submitted_date -> issued_date | source-business | payment-removed | 13 | 0 | 0 | 0 | 13 |  |  |  | 2 |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | 2026-12 | city_only | submitted_date -> issued_date | source-business | inclusive | 13 | 0 | 0 | 0 | 13 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | unassigned | intake | submitted_date -> complete_date | source-business | inclusive | 145 | 0 | 0 | 0 | 145 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | unassigned | city_review | complete_date -> first_comment_date | source-business | inclusive | 145 | 0 | 0 | 0 | 145 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | unassigned | applicant_turn | first_comment_date -> resubmitted_date | source-business | inclusive | 145 | 0 | 0 | 0 | 145 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | unassigned | payment | fee_due_date -> paid_date | source-business | inclusive | 145 | 0 | 0 | 0 | 145 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | unassigned | issuance | paid_date -> issued_date | source-business | inclusive | 145 | 0 | 0 | 0 | 145 |  |  |  |  |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | unassigned | total | submitted_date -> issued_date | source-business | inclusive | 145 | 0 | 0 | 0 | 145 |  |  |  | 2 |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | unassigned | total | submitted_date -> issued_date | source-business | payment-removed | 145 | 0 | 0 | 0 | 145 |  |  |  | 2 |  |
| tyz3-vt28 | permit | fire-sprinkler-permit | fire-permit |  | unassigned | city_only | submitted_date -> issued_date | source-business | inclusive | 145 | 0 | 0 | 0 | 145 |  |  |  |  |  |
| tyz3-vt28 | permit | kitchen-or-bath-remodeling-permit | building-permit |  | 2026-09 | intake | submitted_date -> complete_date | source-business | inclusive | 88 | 0 | 0 | 0 | 88 |  |  |  |  |  |
| tyz3-vt28 | permit | kitchen-or-bath-remodeling-permit | building-permit |  | 2026-09 | city_review | complete_date -> first_comment_date | source-business | inclusive | 88 | 0 | 0 | 0 | 88 |  |  |  |  |  |
| tyz3-vt28 | permit | kitchen-or-bath-remodeling-permit | building-permit |  | 2026-09 | applicant_turn | first_comment_date -> resubmitted_date | source-business | inclusive | 88 | 0 | 0 | 0 | 88 |  |  |  |  |  |
| tyz3-vt28 | permit | kitchen-or-bath-remodeling-permit | building-permit |  | 2026-09 | payment | fee_due_date -> paid_date | source-business | inclusive | 88 | 0 | 0 | 0 | 88 |  |  |  |  |  |
| tyz3-vt28 | permit | kitchen-or-bath-remodeling-permit | building-permit |  | 2026-09 | issuance | paid_date -> issued_date | source-business | inclusive | 88 | 0 | 0 | 0 | 88 |  |  |  |  |  |
| tyz3-vt28 | permit | kitchen-or-bath-remodeling-permit | building-permit |  | 2026-09 | total | submitted_date -> issued_date | source-business | inclusive | 88 | 88 | 0 | 0 | 0 | 3 | 4 | 6 | 2 | 45.45 |
| tyz3-vt28 | permit | kitchen-or-bath-remodeling-permit | building-permit |  | 2026-09 | total | submitted_date -> issued_date | source-business | payment-removed | 88 | 0 | 0 | 0 | 88 |  |  |  | 2 |  |
| tyz3-vt28 | permit | kitchen-or-bath-remodeling-permit | building-permit |  | 2026-09 | city_only | submitted_date -> issued_date | source-business | inclusive | 88 | 0 | 0 | 0 | 88 |  |  |  |  |  |
| tyz3-vt28 | permit | kitchen-or-bath-remodeling-permit | building-permit |  | 2026-10 | intake | submitted_date -> complete_date | source-business | inclusive | 166 | 0 | 0 | 0 | 166 |  |  |  |  |  |
| tyz3-vt28 | permit | kitchen-or-bath-remodeling-permit | building-permit |  | 2026-10 | city_review | complete_date -> first_comment_date | source-business | inclusive | 166 | 0 | 0 | 0 | 166 |  |  |  |  |  |
| tyz3-vt28 | permit | kitchen-or-bath-remodeling-permit | building-permit |  | 2026-10 | applicant_turn | first_comment_date -> resubmitted_date | source-business | inclusive | 166 | 0 | 0 | 0 | 166 |  |  |  |  |  |
| tyz3-vt28 | permit | kitchen-or-bath-remodeling-permit | building-permit |  | 2026-10 | payment | fee_due_date -> paid_date | source-business | inclusive | 166 | 0 | 0 | 0 | 166 |  |  |  |  |  |
| tyz3-vt28 | permit | kitchen-or-bath-remodeling-permit | building-permit |  | 2026-10 | issuance | paid_date -> issued_date | source-business | inclusive | 166 | 0 | 0 | 0 | 166 |  |  |  |  |  |
| tyz3-vt28 | permit | kitchen-or-bath-remodeling-permit | building-permit |  | 2026-10 | total | submitted_date -> issued_date | source-business | inclusive | 166 | 166 | 0 | 0 | 0 | 1 | 3 | 6 | 2 | 73.49 |
| tyz3-vt28 | permit | kitchen-or-bath-remodeling-permit | building-permit |  | 2026-10 | total | submitted_date -> issued_date | source-business | payment-removed | 166 | 0 | 0 | 0 | 166 |  |  |  | 2 |  |
| tyz3-vt28 | permit | kitchen-or-bath-remodeling-permit | building-permit |  | 2026-10 | city_only | submitted_date -> issued_date | source-business | inclusive | 166 | 0 | 0 | 0 | 166 |  |  |  |  |  |
| tyz3-vt28 | permit | kitchen-or-bath-remodeling-permit | building-permit |  | 2026-11 | intake | submitted_date -> complete_date | source-business | inclusive | 136 | 0 | 0 | 0 | 136 |  |  |  |  |  |
| tyz3-vt28 | permit | kitchen-or-bath-remodeling-permit | building-permit |  | 2026-11 | city_review | complete_date -> first_comment_date | source-business | inclusive | 136 | 0 | 0 | 0 | 136 |  |  |  |  |  |
| tyz3-vt28 | permit | kitchen-or-bath-remodeling-permit | building-permit |  | 2026-11 | applicant_turn | first_comment_date -> resubmitted_date | source-business | inclusive | 136 | 0 | 0 | 0 | 136 |  |  |  |  |  |
| tyz3-vt28 | permit | kitchen-or-bath-remodeling-permit | building-permit |  | 2026-11 | payment | fee_due_date -> paid_date | source-business | inclusive | 136 | 0 | 0 | 0 | 136 |  |  |  |  |  |
| tyz3-vt28 | permit | kitchen-or-bath-remodeling-permit | building-permit |  | 2026-11 | issuance | paid_date -> issued_date | source-business | inclusive | 136 | 0 | 0 | 0 | 136 |  |  |  |  |  |
| tyz3-vt28 | permit | kitchen-or-bath-remodeling-permit | building-permit |  | 2026-11 | total | submitted_date -> issued_date | source-business | inclusive | 136 | 136 | 0 | 0 | 0 | 1 | 3 | 8 | 2 | 72.79 |
| tyz3-vt28 | permit | kitchen-or-bath-remodeling-permit | building-permit |  | 2026-11 | total | submitted_date -> issued_date | source-business | payment-removed | 136 | 0 | 0 | 0 | 136 |  |  |  | 2 |  |
| tyz3-vt28 | permit | kitchen-or-bath-remodeling-permit | building-permit |  | 2026-11 | city_only | submitted_date -> issued_date | source-business | inclusive | 136 | 0 | 0 | 0 | 136 |  |  |  |  |  |
| tyz3-vt28 | permit | kitchen-or-bath-remodeling-permit | building-permit |  | 2026-12 | intake | submitted_date -> complete_date | source-business | inclusive | 25 | 0 | 0 | 0 | 25 |  |  |  |  |  |
| tyz3-vt28 | permit | kitchen-or-bath-remodeling-permit | building-permit |  | 2026-12 | city_review | complete_date -> first_comment_date | source-business | inclusive | 25 | 0 | 0 | 0 | 25 |  |  |  |  |  |
| tyz3-vt28 | permit | kitchen-or-bath-remodeling-permit | building-permit |  | 2026-12 | applicant_turn | first_comment_date -> resubmitted_date | source-business | inclusive | 25 | 0 | 0 | 0 | 25 |  |  |  |  |  |
| tyz3-vt28 | permit | kitchen-or-bath-remodeling-permit | building-permit |  | 2026-12 | payment | fee_due_date -> paid_date | source-business | inclusive | 25 | 0 | 0 | 0 | 25 |  |  |  |  |  |
| tyz3-vt28 | permit | kitchen-or-bath-remodeling-permit | building-permit |  | 2026-12 | issuance | paid_date -> issued_date | source-business | inclusive | 25 | 0 | 0 | 0 | 25 |  |  |  |  |  |
| tyz3-vt28 | permit | kitchen-or-bath-remodeling-permit | building-permit |  | 2026-12 | total | submitted_date -> issued_date | source-business | inclusive | 25 | 25 | 0 | 0 | 0 | 1 | 2 | 2 | 2 | 92 |
| tyz3-vt28 | permit | kitchen-or-bath-remodeling-permit | building-permit |  | 2026-12 | total | submitted_date -> issued_date | source-business | payment-removed | 25 | 0 | 0 | 0 | 25 |  |  |  | 2 |  |
| tyz3-vt28 | permit | kitchen-or-bath-remodeling-permit | building-permit |  | 2026-12 | city_only | submitted_date -> issued_date | source-business | inclusive | 25 | 0 | 0 | 0 | 25 |  |  |  |  |  |
| tyz3-vt28 | permit | kitchen-or-bath-remodeling-permit | building-permit |  | unassigned | intake | submitted_date -> complete_date | source-business | inclusive | 99 | 0 | 0 | 0 | 99 |  |  |  |  |  |
| tyz3-vt28 | permit | kitchen-or-bath-remodeling-permit | building-permit |  | unassigned | city_review | complete_date -> first_comment_date | source-business | inclusive | 99 | 0 | 0 | 0 | 99 |  |  |  |  |  |
| tyz3-vt28 | permit | kitchen-or-bath-remodeling-permit | building-permit |  | unassigned | applicant_turn | first_comment_date -> resubmitted_date | source-business | inclusive | 99 | 0 | 0 | 0 | 99 |  |  |  |  |  |
| tyz3-vt28 | permit | kitchen-or-bath-remodeling-permit | building-permit |  | unassigned | payment | fee_due_date -> paid_date | source-business | inclusive | 99 | 0 | 0 | 0 | 99 |  |  |  |  |  |
| tyz3-vt28 | permit | kitchen-or-bath-remodeling-permit | building-permit |  | unassigned | issuance | paid_date -> issued_date | source-business | inclusive | 99 | 0 | 0 | 0 | 99 |  |  |  |  |  |
| tyz3-vt28 | permit | kitchen-or-bath-remodeling-permit | building-permit |  | unassigned | total | submitted_date -> issued_date | source-business | inclusive | 99 | 0 | 0 | 0 | 99 |  |  |  | 2 |  |
| tyz3-vt28 | permit | kitchen-or-bath-remodeling-permit | building-permit |  | unassigned | total | submitted_date -> issued_date | source-business | payment-removed | 99 | 0 | 0 | 0 | 99 |  |  |  | 2 |  |
| tyz3-vt28 | permit | kitchen-or-bath-remodeling-permit | building-permit |  | unassigned | city_only | submitted_date -> issued_date | source-business | inclusive | 99 | 0 | 0 | 0 | 99 |  |  |  |  |  |
| tyz3-vt28 | permit | plumbing-and-mechanical-permit | plumbing-permit |  | 2026-08 | intake | submitted_date -> complete_date | source-business | inclusive | 6 | 0 | 0 | 0 | 6 |  |  |  |  |  |
| tyz3-vt28 | permit | plumbing-and-mechanical-permit | plumbing-permit |  | 2026-08 | city_review | complete_date -> first_comment_date | source-business | inclusive | 6 | 0 | 0 | 0 | 6 |  |  |  |  |  |
| tyz3-vt28 | permit | plumbing-and-mechanical-permit | plumbing-permit |  | 2026-08 | applicant_turn | first_comment_date -> resubmitted_date | source-business | inclusive | 6 | 0 | 0 | 0 | 6 |  |  |  |  |  |
| tyz3-vt28 | permit | plumbing-and-mechanical-permit | plumbing-permit |  | 2026-08 | payment | fee_due_date -> paid_date | source-business | inclusive | 6 | 0 | 0 | 0 | 6 |  |  |  |  |  |
| tyz3-vt28 | permit | plumbing-and-mechanical-permit | plumbing-permit |  | 2026-08 | issuance | paid_date -> issued_date | source-business | inclusive | 6 | 0 | 0 | 0 | 6 |  |  |  |  |  |
| tyz3-vt28 | permit | plumbing-and-mechanical-permit | plumbing-permit |  | 2026-08 | total | submitted_date -> issued_date | source-business | inclusive | 6 | 6 | 0 | 0 | 0 | 1 | 3.25 | 14.5 | 2 | 66.67 |
| tyz3-vt28 | permit | plumbing-and-mechanical-permit | plumbing-permit |  | 2026-08 | total | submitted_date -> issued_date | source-business | payment-removed | 6 | 0 | 0 | 0 | 6 |  |  |  | 2 |  |
| tyz3-vt28 | permit | plumbing-and-mechanical-permit | plumbing-permit |  | 2026-08 | city_only | submitted_date -> issued_date | source-business | inclusive | 6 | 0 | 0 | 0 | 6 |  |  |  |  |  |
| tyz3-vt28 | permit | plumbing-and-mechanical-permit | plumbing-permit |  | 2026-09 | intake | submitted_date -> complete_date | source-business | inclusive | 634 | 0 | 0 | 0 | 634 |  |  |  |  |  |
| tyz3-vt28 | permit | plumbing-and-mechanical-permit | plumbing-permit |  | 2026-09 | city_review | complete_date -> first_comment_date | source-business | inclusive | 634 | 0 | 0 | 0 | 634 |  |  |  |  |  |
| tyz3-vt28 | permit | plumbing-and-mechanical-permit | plumbing-permit |  | 2026-09 | applicant_turn | first_comment_date -> resubmitted_date | source-business | inclusive | 634 | 0 | 0 | 0 | 634 |  |  |  |  |  |
| tyz3-vt28 | permit | plumbing-and-mechanical-permit | plumbing-permit |  | 2026-09 | payment | fee_due_date -> paid_date | source-business | inclusive | 634 | 0 | 0 | 0 | 634 |  |  |  |  |  |
| tyz3-vt28 | permit | plumbing-and-mechanical-permit | plumbing-permit |  | 2026-09 | issuance | paid_date -> issued_date | source-business | inclusive | 634 | 0 | 0 | 0 | 634 |  |  |  |  |  |
| tyz3-vt28 | permit | plumbing-and-mechanical-permit | plumbing-permit |  | 2026-09 | total | submitted_date -> issued_date | source-business | inclusive | 634 | 634 | 0 | 0 | 0 | 1 | 4 | 5 | 2 | 58.83 |
| tyz3-vt28 | permit | plumbing-and-mechanical-permit | plumbing-permit |  | 2026-09 | total | submitted_date -> issued_date | source-business | payment-removed | 634 | 0 | 0 | 0 | 634 |  |  |  | 2 |  |
| tyz3-vt28 | permit | plumbing-and-mechanical-permit | plumbing-permit |  | 2026-09 | city_only | submitted_date -> issued_date | source-business | inclusive | 634 | 0 | 0 | 0 | 634 |  |  |  |  |  |
| tyz3-vt28 | permit | plumbing-and-mechanical-permit | plumbing-permit |  | 2026-10 | intake | submitted_date -> complete_date | source-business | inclusive | 1351 | 0 | 0 | 0 | 1351 |  |  |  |  |  |
| tyz3-vt28 | permit | plumbing-and-mechanical-permit | plumbing-permit |  | 2026-10 | city_review | complete_date -> first_comment_date | source-business | inclusive | 1351 | 0 | 0 | 0 | 1351 |  |  |  |  |  |
| tyz3-vt28 | permit | plumbing-and-mechanical-permit | plumbing-permit |  | 2026-10 | applicant_turn | first_comment_date -> resubmitted_date | source-business | inclusive | 1351 | 0 | 0 | 0 | 1351 |  |  |  |  |  |
| tyz3-vt28 | permit | plumbing-and-mechanical-permit | plumbing-permit |  | 2026-10 | payment | fee_due_date -> paid_date | source-business | inclusive | 1351 | 0 | 0 | 0 | 1351 |  |  |  |  |  |
| tyz3-vt28 | permit | plumbing-and-mechanical-permit | plumbing-permit |  | 2026-10 | issuance | paid_date -> issued_date | source-business | inclusive | 1351 | 0 | 0 | 0 | 1351 |  |  |  |  |  |
| tyz3-vt28 | permit | plumbing-and-mechanical-permit | plumbing-permit |  | 2026-10 | total | submitted_date -> issued_date | source-business | inclusive | 1351 | 1351 | 0 | 0 | 0 | 1 | 2 | 4 | 2 | 82.16 |
| tyz3-vt28 | permit | plumbing-and-mechanical-permit | plumbing-permit |  | 2026-10 | total | submitted_date -> issued_date | source-business | payment-removed | 1351 | 0 | 0 | 0 | 1351 |  |  |  | 2 |  |
| tyz3-vt28 | permit | plumbing-and-mechanical-permit | plumbing-permit |  | 2026-10 | city_only | submitted_date -> issued_date | source-business | inclusive | 1351 | 0 | 0 | 0 | 1351 |  |  |  |  |  |
| tyz3-vt28 | permit | plumbing-and-mechanical-permit | plumbing-permit |  | 2026-11 | intake | submitted_date -> complete_date | source-business | inclusive | 1067 | 0 | 0 | 0 | 1067 |  |  |  |  |  |
| tyz3-vt28 | permit | plumbing-and-mechanical-permit | plumbing-permit |  | 2026-11 | city_review | complete_date -> first_comment_date | source-business | inclusive | 1067 | 0 | 0 | 0 | 1067 |  |  |  |  |  |
| tyz3-vt28 | permit | plumbing-and-mechanical-permit | plumbing-permit |  | 2026-11 | applicant_turn | first_comment_date -> resubmitted_date | source-business | inclusive | 1067 | 0 | 0 | 0 | 1067 |  |  |  |  |  |
| tyz3-vt28 | permit | plumbing-and-mechanical-permit | plumbing-permit |  | 2026-11 | payment | fee_due_date -> paid_date | source-business | inclusive | 1067 | 0 | 0 | 0 | 1067 |  |  |  |  |  |
| tyz3-vt28 | permit | plumbing-and-mechanical-permit | plumbing-permit |  | 2026-11 | issuance | paid_date -> issued_date | source-business | inclusive | 1067 | 0 | 0 | 0 | 1067 |  |  |  |  |  |
| tyz3-vt28 | permit | plumbing-and-mechanical-permit | plumbing-permit |  | 2026-11 | total | submitted_date -> issued_date | source-business | inclusive | 1067 | 1067 | 0 | 0 | 0 | 1 | 2 | 4 | 2 | 86.04 |
| tyz3-vt28 | permit | plumbing-and-mechanical-permit | plumbing-permit |  | 2026-11 | total | submitted_date -> issued_date | source-business | payment-removed | 1067 | 0 | 0 | 0 | 1067 |  |  |  | 2 |  |
| tyz3-vt28 | permit | plumbing-and-mechanical-permit | plumbing-permit |  | 2026-11 | city_only | submitted_date -> issued_date | source-business | inclusive | 1067 | 0 | 0 | 0 | 1067 |  |  |  |  |  |
| tyz3-vt28 | permit | plumbing-and-mechanical-permit | plumbing-permit |  | 2026-12 | intake | submitted_date -> complete_date | source-business | inclusive | 197 | 0 | 0 | 0 | 197 |  |  |  |  |  |
| tyz3-vt28 | permit | plumbing-and-mechanical-permit | plumbing-permit |  | 2026-12 | city_review | complete_date -> first_comment_date | source-business | inclusive | 197 | 0 | 0 | 0 | 197 |  |  |  |  |  |
| tyz3-vt28 | permit | plumbing-and-mechanical-permit | plumbing-permit |  | 2026-12 | applicant_turn | first_comment_date -> resubmitted_date | source-business | inclusive | 197 | 0 | 0 | 0 | 197 |  |  |  |  |  |
| tyz3-vt28 | permit | plumbing-and-mechanical-permit | plumbing-permit |  | 2026-12 | payment | fee_due_date -> paid_date | source-business | inclusive | 197 | 0 | 0 | 0 | 197 |  |  |  |  |  |
| tyz3-vt28 | permit | plumbing-and-mechanical-permit | plumbing-permit |  | 2026-12 | issuance | paid_date -> issued_date | source-business | inclusive | 197 | 0 | 0 | 0 | 197 |  |  |  |  |  |
| tyz3-vt28 | permit | plumbing-and-mechanical-permit | plumbing-permit |  | 2026-12 | total | submitted_date -> issued_date | source-business | inclusive | 197 | 197 | 0 | 0 | 0 | 1 | 2 | 4 | 2 | 77.66 |
| tyz3-vt28 | permit | plumbing-and-mechanical-permit | plumbing-permit |  | 2026-12 | total | submitted_date -> issued_date | source-business | payment-removed | 197 | 0 | 0 | 0 | 197 |  |  |  | 2 |  |
| tyz3-vt28 | permit | plumbing-and-mechanical-permit | plumbing-permit |  | 2026-12 | city_only | submitted_date -> issued_date | source-business | inclusive | 197 | 0 | 0 | 0 | 197 |  |  |  |  |  |
| tyz3-vt28 | permit | plumbing-and-mechanical-permit | plumbing-permit |  | unassigned | intake | submitted_date -> complete_date | source-business | inclusive | 385 | 0 | 0 | 0 | 385 |  |  |  |  |  |
| tyz3-vt28 | permit | plumbing-and-mechanical-permit | plumbing-permit |  | unassigned | city_review | complete_date -> first_comment_date | source-business | inclusive | 385 | 0 | 0 | 0 | 385 |  |  |  |  |  |
| tyz3-vt28 | permit | plumbing-and-mechanical-permit | plumbing-permit |  | unassigned | applicant_turn | first_comment_date -> resubmitted_date | source-business | inclusive | 385 | 0 | 0 | 0 | 385 |  |  |  |  |  |
| tyz3-vt28 | permit | plumbing-and-mechanical-permit | plumbing-permit |  | unassigned | payment | fee_due_date -> paid_date | source-business | inclusive | 385 | 0 | 0 | 0 | 385 |  |  |  |  |  |
| tyz3-vt28 | permit | plumbing-and-mechanical-permit | plumbing-permit |  | unassigned | issuance | paid_date -> issued_date | source-business | inclusive | 385 | 0 | 0 | 0 | 385 |  |  |  |  |  |
| tyz3-vt28 | permit | plumbing-and-mechanical-permit | plumbing-permit |  | unassigned | total | submitted_date -> issued_date | source-business | inclusive | 385 | 0 | 0 | 0 | 385 |  |  |  | 2 |  |
| tyz3-vt28 | permit | plumbing-and-mechanical-permit | plumbing-permit |  | unassigned | total | submitted_date -> issued_date | source-business | payment-removed | 385 | 0 | 0 | 0 | 385 |  |  |  | 2 |  |
| tyz3-vt28 | permit | plumbing-and-mechanical-permit | plumbing-permit |  | unassigned | city_only | submitted_date -> issued_date | source-business | inclusive | 385 | 0 | 0 | 0 | 385 |  |  |  |  |  |
| tyz3-vt28 | permit | reroofing-permit | building-permit |  | 2026-06 | intake | submitted_date -> complete_date | source-business | inclusive | 21 | 0 | 0 | 0 | 21 |  |  |  |  |  |
| tyz3-vt28 | permit | reroofing-permit | building-permit |  | 2026-06 | city_review | complete_date -> first_comment_date | source-business | inclusive | 21 | 0 | 0 | 0 | 21 |  |  |  |  |  |
| tyz3-vt28 | permit | reroofing-permit | building-permit |  | 2026-06 | applicant_turn | first_comment_date -> resubmitted_date | source-business | inclusive | 21 | 0 | 0 | 0 | 21 |  |  |  |  |  |
| tyz3-vt28 | permit | reroofing-permit | building-permit |  | 2026-06 | payment | fee_due_date -> paid_date | source-business | inclusive | 21 | 0 | 0 | 0 | 21 |  |  |  |  |  |
| tyz3-vt28 | permit | reroofing-permit | building-permit |  | 2026-06 | issuance | paid_date -> issued_date | source-business | inclusive | 21 | 0 | 0 | 0 | 21 |  |  |  |  |  |
| tyz3-vt28 | permit | reroofing-permit | building-permit |  | 2026-06 | total | submitted_date -> issued_date | source-business | inclusive | 21 | 21 | 0 | 0 | 0 | 1 | 1 | 2 | 2 | 95.24 |
| tyz3-vt28 | permit | reroofing-permit | building-permit |  | 2026-06 | total | submitted_date -> issued_date | source-business | payment-removed | 21 | 0 | 0 | 0 | 21 |  |  |  | 2 |  |
| tyz3-vt28 | permit | reroofing-permit | building-permit |  | 2026-06 | city_only | submitted_date -> issued_date | source-business | inclusive | 21 | 0 | 0 | 0 | 21 |  |  |  |  |  |
| tyz3-vt28 | permit | reroofing-permit | building-permit |  | 2026-07 | intake | submitted_date -> complete_date | source-business | inclusive | 364 | 0 | 0 | 0 | 364 |  |  |  |  |  |
| tyz3-vt28 | permit | reroofing-permit | building-permit |  | 2026-07 | city_review | complete_date -> first_comment_date | source-business | inclusive | 364 | 0 | 0 | 0 | 364 |  |  |  |  |  |
| tyz3-vt28 | permit | reroofing-permit | building-permit |  | 2026-07 | applicant_turn | first_comment_date -> resubmitted_date | source-business | inclusive | 364 | 0 | 0 | 0 | 364 |  |  |  |  |  |
| tyz3-vt28 | permit | reroofing-permit | building-permit |  | 2026-07 | payment | fee_due_date -> paid_date | source-business | inclusive | 364 | 0 | 0 | 0 | 364 |  |  |  |  |  |
| tyz3-vt28 | permit | reroofing-permit | building-permit |  | 2026-07 | issuance | paid_date -> issued_date | source-business | inclusive | 364 | 0 | 0 | 0 | 364 |  |  |  |  |  |
| tyz3-vt28 | permit | reroofing-permit | building-permit |  | 2026-07 | total | submitted_date -> issued_date | source-business | inclusive | 364 | 364 | 0 | 0 | 0 | 2 | 3 | 5 | 2 | 69.51 |
| tyz3-vt28 | permit | reroofing-permit | building-permit |  | 2026-07 | total | submitted_date -> issued_date | source-business | payment-removed | 364 | 0 | 0 | 0 | 364 |  |  |  | 2 |  |
| tyz3-vt28 | permit | reroofing-permit | building-permit |  | 2026-07 | city_only | submitted_date -> issued_date | source-business | inclusive | 364 | 0 | 0 | 0 | 364 |  |  |  |  |  |
| tyz3-vt28 | permit | reroofing-permit | building-permit |  | 2026-08 | intake | submitted_date -> complete_date | source-business | inclusive | 354 | 0 | 0 | 0 | 354 |  |  |  |  |  |
| tyz3-vt28 | permit | reroofing-permit | building-permit |  | 2026-08 | city_review | complete_date -> first_comment_date | source-business | inclusive | 354 | 0 | 0 | 0 | 354 |  |  |  |  |  |
| tyz3-vt28 | permit | reroofing-permit | building-permit |  | 2026-08 | applicant_turn | first_comment_date -> resubmitted_date | source-business | inclusive | 354 | 0 | 0 | 0 | 354 |  |  |  |  |  |
| tyz3-vt28 | permit | reroofing-permit | building-permit |  | 2026-08 | payment | fee_due_date -> paid_date | source-business | inclusive | 354 | 0 | 0 | 0 | 354 |  |  |  |  |  |
| tyz3-vt28 | permit | reroofing-permit | building-permit |  | 2026-08 | issuance | paid_date -> issued_date | source-business | inclusive | 354 | 0 | 0 | 0 | 354 |  |  |  |  |  |
| tyz3-vt28 | permit | reroofing-permit | building-permit |  | 2026-08 | total | submitted_date -> issued_date | source-business | inclusive | 354 | 354 | 0 | 0 | 0 | 1 | 3 | 7.7 | 2 | 64.41 |
| tyz3-vt28 | permit | reroofing-permit | building-permit |  | 2026-08 | total | submitted_date -> issued_date | source-business | payment-removed | 354 | 0 | 0 | 0 | 354 |  |  |  | 2 |  |
| tyz3-vt28 | permit | reroofing-permit | building-permit |  | 2026-08 | city_only | submitted_date -> issued_date | source-business | inclusive | 354 | 0 | 0 | 0 | 354 |  |  |  |  |  |
| tyz3-vt28 | permit | reroofing-permit | building-permit |  | 2026-09 | intake | submitted_date -> complete_date | source-business | inclusive | 384 | 0 | 0 | 0 | 384 |  |  |  |  |  |
| tyz3-vt28 | permit | reroofing-permit | building-permit |  | 2026-09 | city_review | complete_date -> first_comment_date | source-business | inclusive | 384 | 0 | 0 | 0 | 384 |  |  |  |  |  |
| tyz3-vt28 | permit | reroofing-permit | building-permit |  | 2026-09 | applicant_turn | first_comment_date -> resubmitted_date | source-business | inclusive | 384 | 0 | 0 | 0 | 384 |  |  |  |  |  |
| tyz3-vt28 | permit | reroofing-permit | building-permit |  | 2026-09 | payment | fee_due_date -> paid_date | source-business | inclusive | 384 | 0 | 0 | 0 | 384 |  |  |  |  |  |
| tyz3-vt28 | permit | reroofing-permit | building-permit |  | 2026-09 | issuance | paid_date -> issued_date | source-business | inclusive | 384 | 0 | 0 | 0 | 384 |  |  |  |  |  |
| tyz3-vt28 | permit | reroofing-permit | building-permit |  | 2026-09 | total | submitted_date -> issued_date | source-business | inclusive | 384 | 384 | 0 | 0 | 0 | 3 | 5 | 8 | 2 | 49.74 |
| tyz3-vt28 | permit | reroofing-permit | building-permit |  | 2026-09 | total | submitted_date -> issued_date | source-business | payment-removed | 384 | 0 | 0 | 0 | 384 |  |  |  | 2 |  |
| tyz3-vt28 | permit | reroofing-permit | building-permit |  | 2026-09 | city_only | submitted_date -> issued_date | source-business | inclusive | 384 | 0 | 0 | 0 | 384 |  |  |  |  |  |
| tyz3-vt28 | permit | reroofing-permit | building-permit |  | 2026-10 | intake | submitted_date -> complete_date | source-business | inclusive | 471 | 0 | 0 | 0 | 471 |  |  |  |  |  |
| tyz3-vt28 | permit | reroofing-permit | building-permit |  | 2026-10 | city_review | complete_date -> first_comment_date | source-business | inclusive | 471 | 0 | 0 | 0 | 471 |  |  |  |  |  |
| tyz3-vt28 | permit | reroofing-permit | building-permit |  | 2026-10 | applicant_turn | first_comment_date -> resubmitted_date | source-business | inclusive | 471 | 0 | 0 | 0 | 471 |  |  |  |  |  |
| tyz3-vt28 | permit | reroofing-permit | building-permit |  | 2026-10 | payment | fee_due_date -> paid_date | source-business | inclusive | 471 | 0 | 0 | 0 | 471 |  |  |  |  |  |
| tyz3-vt28 | permit | reroofing-permit | building-permit |  | 2026-10 | issuance | paid_date -> issued_date | source-business | inclusive | 471 | 0 | 0 | 0 | 471 |  |  |  |  |  |
| tyz3-vt28 | permit | reroofing-permit | building-permit |  | 2026-10 | total | submitted_date -> issued_date | source-business | inclusive | 471 | 471 | 0 | 0 | 0 | 2 | 4 | 7 | 2 | 60.72 |
| tyz3-vt28 | permit | reroofing-permit | building-permit |  | 2026-10 | total | submitted_date -> issued_date | source-business | payment-removed | 471 | 0 | 0 | 0 | 471 |  |  |  | 2 |  |
| tyz3-vt28 | permit | reroofing-permit | building-permit |  | 2026-10 | city_only | submitted_date -> issued_date | source-business | inclusive | 471 | 0 | 0 | 0 | 471 |  |  |  |  |  |
| tyz3-vt28 | permit | reroofing-permit | building-permit |  | 2026-11 | intake | submitted_date -> complete_date | source-business | inclusive | 306 | 0 | 0 | 0 | 306 |  |  |  |  |  |
| tyz3-vt28 | permit | reroofing-permit | building-permit |  | 2026-11 | city_review | complete_date -> first_comment_date | source-business | inclusive | 306 | 0 | 0 | 0 | 306 |  |  |  |  |  |
| tyz3-vt28 | permit | reroofing-permit | building-permit |  | 2026-11 | applicant_turn | first_comment_date -> resubmitted_date | source-business | inclusive | 306 | 0 | 0 | 0 | 306 |  |  |  |  |  |
| tyz3-vt28 | permit | reroofing-permit | building-permit |  | 2026-11 | payment | fee_due_date -> paid_date | source-business | inclusive | 306 | 0 | 0 | 0 | 306 |  |  |  |  |  |
| tyz3-vt28 | permit | reroofing-permit | building-permit |  | 2026-11 | issuance | paid_date -> issued_date | source-business | inclusive | 306 | 0 | 0 | 0 | 306 |  |  |  |  |  |
| tyz3-vt28 | permit | reroofing-permit | building-permit |  | 2026-11 | total | submitted_date -> issued_date | source-business | inclusive | 306 | 306 | 0 | 0 | 0 | 2 | 3 | 8 | 2 | 66.99 |
| tyz3-vt28 | permit | reroofing-permit | building-permit |  | 2026-11 | total | submitted_date -> issued_date | source-business | payment-removed | 306 | 0 | 0 | 0 | 306 |  |  |  | 2 |  |
| tyz3-vt28 | permit | reroofing-permit | building-permit |  | 2026-11 | city_only | submitted_date -> issued_date | source-business | inclusive | 306 | 0 | 0 | 0 | 306 |  |  |  |  |  |
| tyz3-vt28 | permit | reroofing-permit | building-permit |  | 2026-12 | intake | submitted_date -> complete_date | source-business | inclusive | 60 | 0 | 0 | 0 | 60 |  |  |  |  |  |
| tyz3-vt28 | permit | reroofing-permit | building-permit |  | 2026-12 | city_review | complete_date -> first_comment_date | source-business | inclusive | 60 | 0 | 0 | 0 | 60 |  |  |  |  |  |
| tyz3-vt28 | permit | reroofing-permit | building-permit |  | 2026-12 | applicant_turn | first_comment_date -> resubmitted_date | source-business | inclusive | 60 | 0 | 0 | 0 | 60 |  |  |  |  |  |
| tyz3-vt28 | permit | reroofing-permit | building-permit |  | 2026-12 | payment | fee_due_date -> paid_date | source-business | inclusive | 60 | 0 | 0 | 0 | 60 |  |  |  |  |  |
| tyz3-vt28 | permit | reroofing-permit | building-permit |  | 2026-12 | issuance | paid_date -> issued_date | source-business | inclusive | 60 | 0 | 0 | 0 | 60 |  |  |  |  |  |
| tyz3-vt28 | permit | reroofing-permit | building-permit |  | 2026-12 | total | submitted_date -> issued_date | source-business | inclusive | 60 | 60 | 0 | 0 | 0 | 1 | 4 | 7.1 | 2 | 65 |
| tyz3-vt28 | permit | reroofing-permit | building-permit |  | 2026-12 | total | submitted_date -> issued_date | source-business | payment-removed | 60 | 0 | 0 | 0 | 60 |  |  |  | 2 |  |
| tyz3-vt28 | permit | reroofing-permit | building-permit |  | 2026-12 | city_only | submitted_date -> issued_date | source-business | inclusive | 60 | 0 | 0 | 0 | 60 |  |  |  |  |  |
| tyz3-vt28 | permit | reroofing-permit | building-permit |  | unassigned | intake | submitted_date -> complete_date | source-business | inclusive | 149 | 0 | 0 | 0 | 149 |  |  |  |  |  |
| tyz3-vt28 | permit | reroofing-permit | building-permit |  | unassigned | city_review | complete_date -> first_comment_date | source-business | inclusive | 149 | 0 | 0 | 0 | 149 |  |  |  |  |  |
| tyz3-vt28 | permit | reroofing-permit | building-permit |  | unassigned | applicant_turn | first_comment_date -> resubmitted_date | source-business | inclusive | 149 | 0 | 0 | 0 | 149 |  |  |  |  |  |
| tyz3-vt28 | permit | reroofing-permit | building-permit |  | unassigned | payment | fee_due_date -> paid_date | source-business | inclusive | 149 | 0 | 0 | 0 | 149 |  |  |  |  |  |
| tyz3-vt28 | permit | reroofing-permit | building-permit |  | unassigned | issuance | paid_date -> issued_date | source-business | inclusive | 149 | 0 | 0 | 0 | 149 |  |  |  |  |  |
| tyz3-vt28 | permit | reroofing-permit | building-permit |  | unassigned | total | submitted_date -> issued_date | source-business | inclusive | 149 | 0 | 0 | 0 | 149 |  |  |  | 2 |  |
| tyz3-vt28 | permit | reroofing-permit | building-permit |  | unassigned | total | submitted_date -> issued_date | source-business | payment-removed | 149 | 0 | 0 | 0 | 149 |  |  |  | 2 |  |
| tyz3-vt28 | permit | reroofing-permit | building-permit |  | unassigned | city_only | submitted_date -> issued_date | source-business | inclusive | 149 | 0 | 0 | 0 | 149 |  |  |  |  |  |
| tyz3-vt28 | permit | reroofing-permit | unknown |  | unassigned | intake | submitted_date -> complete_date | source-business | inclusive | 1 | 0 | 0 | 0 | 1 |  |  |  |  |  |
| tyz3-vt28 | permit | reroofing-permit | unknown |  | unassigned | city_review | complete_date -> first_comment_date | source-business | inclusive | 1 | 0 | 0 | 0 | 1 |  |  |  |  |  |
| tyz3-vt28 | permit | reroofing-permit | unknown |  | unassigned | applicant_turn | first_comment_date -> resubmitted_date | source-business | inclusive | 1 | 0 | 0 | 0 | 1 |  |  |  |  |  |
| tyz3-vt28 | permit | reroofing-permit | unknown |  | unassigned | payment | fee_due_date -> paid_date | source-business | inclusive | 1 | 0 | 0 | 0 | 1 |  |  |  |  |  |
| tyz3-vt28 | permit | reroofing-permit | unknown |  | unassigned | issuance | paid_date -> issued_date | source-business | inclusive | 1 | 0 | 0 | 0 | 1 |  |  |  |  |  |
| tyz3-vt28 | permit | reroofing-permit | unknown |  | unassigned | total | submitted_date -> issued_date | source-business | inclusive | 1 | 0 | 0 | 0 | 1 |  |  |  | 2 |  |
| tyz3-vt28 | permit | reroofing-permit | unknown |  | unassigned | total | submitted_date -> issued_date | source-business | payment-removed | 1 | 0 | 0 | 0 | 1 |  |  |  | 2 |  |
| tyz3-vt28 | permit | reroofing-permit | unknown |  | unassigned | city_only | submitted_date -> issued_date | source-business | inclusive | 1 | 0 | 0 | 0 | 1 |  |  |  |  |  |
| tyz3-vt28 | permit | sign-or-awning-permit | building-permit |  | 2026-07 | intake | submitted_date -> complete_date | source-business | inclusive | 5 | 0 | 0 | 0 | 5 |  |  |  |  |  |
| tyz3-vt28 | permit | sign-or-awning-permit | building-permit |  | 2026-07 | city_review | complete_date -> first_comment_date | source-business | inclusive | 5 | 0 | 0 | 0 | 5 |  |  |  |  |  |
| tyz3-vt28 | permit | sign-or-awning-permit | building-permit |  | 2026-07 | applicant_turn | first_comment_date -> resubmitted_date | source-business | inclusive | 5 | 0 | 0 | 0 | 5 |  |  |  |  |  |
| tyz3-vt28 | permit | sign-or-awning-permit | building-permit |  | 2026-07 | payment | fee_due_date -> paid_date | source-business | inclusive | 5 | 0 | 0 | 0 | 5 |  |  |  |  |  |
| tyz3-vt28 | permit | sign-or-awning-permit | building-permit |  | 2026-07 | issuance | paid_date -> issued_date | source-business | inclusive | 5 | 0 | 0 | 0 | 5 |  |  |  |  |  |
| tyz3-vt28 | permit | sign-or-awning-permit | building-permit |  | 2026-07 | total | submitted_date -> issued_date | source-business | inclusive | 5 | 5 | 0 | 0 | 0 | 12 | 13 | 14.2 | 2 | 0 |
| tyz3-vt28 | permit | sign-or-awning-permit | building-permit |  | 2026-07 | total | submitted_date -> issued_date | source-business | payment-removed | 5 | 0 | 0 | 0 | 5 |  |  |  | 2 |  |
| tyz3-vt28 | permit | sign-or-awning-permit | building-permit |  | 2026-07 | city_only | submitted_date -> issued_date | source-business | inclusive | 5 | 0 | 0 | 0 | 5 |  |  |  |  |  |
| tyz3-vt28 | permit | sign-or-awning-permit | building-permit |  | 2026-08 | intake | submitted_date -> complete_date | source-business | inclusive | 12 | 0 | 0 | 0 | 12 |  |  |  |  |  |
| tyz3-vt28 | permit | sign-or-awning-permit | building-permit |  | 2026-08 | city_review | complete_date -> first_comment_date | source-business | inclusive | 12 | 0 | 0 | 0 | 12 |  |  |  |  |  |
| tyz3-vt28 | permit | sign-or-awning-permit | building-permit |  | 2026-08 | applicant_turn | first_comment_date -> resubmitted_date | source-business | inclusive | 12 | 0 | 0 | 0 | 12 |  |  |  |  |  |
| tyz3-vt28 | permit | sign-or-awning-permit | building-permit |  | 2026-08 | payment | fee_due_date -> paid_date | source-business | inclusive | 12 | 0 | 0 | 0 | 12 |  |  |  |  |  |
| tyz3-vt28 | permit | sign-or-awning-permit | building-permit |  | 2026-08 | issuance | paid_date -> issued_date | source-business | inclusive | 12 | 0 | 0 | 0 | 12 |  |  |  |  |  |
| tyz3-vt28 | permit | sign-or-awning-permit | building-permit |  | 2026-08 | total | submitted_date -> issued_date | source-business | inclusive | 12 | 12 | 0 | 0 | 0 | 20 | 29 | 29 | 2 | 0 |
| tyz3-vt28 | permit | sign-or-awning-permit | building-permit |  | 2026-08 | total | submitted_date -> issued_date | source-business | payment-removed | 12 | 0 | 0 | 0 | 12 |  |  |  | 2 |  |
| tyz3-vt28 | permit | sign-or-awning-permit | building-permit |  | 2026-08 | city_only | submitted_date -> issued_date | source-business | inclusive | 12 | 0 | 0 | 0 | 12 |  |  |  |  |  |
| tyz3-vt28 | permit | sign-or-awning-permit | building-permit |  | 2026-09 | intake | submitted_date -> complete_date | source-business | inclusive | 19 | 0 | 0 | 0 | 19 |  |  |  |  |  |
| tyz3-vt28 | permit | sign-or-awning-permit | building-permit |  | 2026-09 | city_review | complete_date -> first_comment_date | source-business | inclusive | 19 | 0 | 0 | 0 | 19 |  |  |  |  |  |
| tyz3-vt28 | permit | sign-or-awning-permit | building-permit |  | 2026-09 | applicant_turn | first_comment_date -> resubmitted_date | source-business | inclusive | 19 | 0 | 0 | 0 | 19 |  |  |  |  |  |
| tyz3-vt28 | permit | sign-or-awning-permit | building-permit |  | 2026-09 | payment | fee_due_date -> paid_date | source-business | inclusive | 19 | 0 | 0 | 0 | 19 |  |  |  |  |  |
| tyz3-vt28 | permit | sign-or-awning-permit | building-permit |  | 2026-09 | issuance | paid_date -> issued_date | source-business | inclusive | 19 | 0 | 0 | 0 | 19 |  |  |  |  |  |
| tyz3-vt28 | permit | sign-or-awning-permit | building-permit |  | 2026-09 | total | submitted_date -> issued_date | source-business | inclusive | 19 | 19 | 0 | 0 | 0 | 28 | 37 | 47.4 | 2 | 0 |
| tyz3-vt28 | permit | sign-or-awning-permit | building-permit |  | 2026-09 | total | submitted_date -> issued_date | source-business | payment-removed | 19 | 0 | 0 | 0 | 19 |  |  |  | 2 |  |
| tyz3-vt28 | permit | sign-or-awning-permit | building-permit |  | 2026-09 | city_only | submitted_date -> issued_date | source-business | inclusive | 19 | 0 | 0 | 0 | 19 |  |  |  |  |  |
| tyz3-vt28 | permit | sign-or-awning-permit | building-permit |  | 2026-10 | intake | submitted_date -> complete_date | source-business | inclusive | 16 | 0 | 0 | 0 | 16 |  |  |  |  |  |
| tyz3-vt28 | permit | sign-or-awning-permit | building-permit |  | 2026-10 | city_review | complete_date -> first_comment_date | source-business | inclusive | 16 | 0 | 0 | 0 | 16 |  |  |  |  |  |
| tyz3-vt28 | permit | sign-or-awning-permit | building-permit |  | 2026-10 | applicant_turn | first_comment_date -> resubmitted_date | source-business | inclusive | 16 | 0 | 0 | 0 | 16 |  |  |  |  |  |
| tyz3-vt28 | permit | sign-or-awning-permit | building-permit |  | 2026-10 | payment | fee_due_date -> paid_date | source-business | inclusive | 16 | 0 | 0 | 0 | 16 |  |  |  |  |  |
| tyz3-vt28 | permit | sign-or-awning-permit | building-permit |  | 2026-10 | issuance | paid_date -> issued_date | source-business | inclusive | 16 | 0 | 0 | 0 | 16 |  |  |  |  |  |
| tyz3-vt28 | permit | sign-or-awning-permit | building-permit |  | 2026-10 | total | submitted_date -> issued_date | source-business | inclusive | 16 | 16 | 0 | 0 | 0 | 23.5 | 30.25 | 43.5 | 2 | 0 |
| tyz3-vt28 | permit | sign-or-awning-permit | building-permit |  | 2026-10 | total | submitted_date -> issued_date | source-business | payment-removed | 16 | 0 | 0 | 0 | 16 |  |  |  | 2 |  |
| tyz3-vt28 | permit | sign-or-awning-permit | building-permit |  | 2026-10 | city_only | submitted_date -> issued_date | source-business | inclusive | 16 | 0 | 0 | 0 | 16 |  |  |  |  |  |
| tyz3-vt28 | permit | sign-or-awning-permit | building-permit |  | 2026-11 | intake | submitted_date -> complete_date | source-business | inclusive | 25 | 0 | 0 | 0 | 25 |  |  |  |  |  |
| tyz3-vt28 | permit | sign-or-awning-permit | building-permit |  | 2026-11 | city_review | complete_date -> first_comment_date | source-business | inclusive | 25 | 0 | 0 | 0 | 25 |  |  |  |  |  |
| tyz3-vt28 | permit | sign-or-awning-permit | building-permit |  | 2026-11 | applicant_turn | first_comment_date -> resubmitted_date | source-business | inclusive | 25 | 0 | 0 | 0 | 25 |  |  |  |  |  |
| tyz3-vt28 | permit | sign-or-awning-permit | building-permit |  | 2026-11 | payment | fee_due_date -> paid_date | source-business | inclusive | 25 | 0 | 0 | 0 | 25 |  |  |  |  |  |
| tyz3-vt28 | permit | sign-or-awning-permit | building-permit |  | 2026-11 | issuance | paid_date -> issued_date | source-business | inclusive | 25 | 0 | 0 | 0 | 25 |  |  |  |  |  |
| tyz3-vt28 | permit | sign-or-awning-permit | building-permit |  | 2026-11 | total | submitted_date -> issued_date | source-business | inclusive | 25 | 25 | 0 | 0 | 0 | 25 | 46 | 54.6 | 2 | 0 |
| tyz3-vt28 | permit | sign-or-awning-permit | building-permit |  | 2026-11 | total | submitted_date -> issued_date | source-business | payment-removed | 25 | 0 | 0 | 0 | 25 |  |  |  | 2 |  |
| tyz3-vt28 | permit | sign-or-awning-permit | building-permit |  | 2026-11 | city_only | submitted_date -> issued_date | source-business | inclusive | 25 | 0 | 0 | 0 | 25 |  |  |  |  |  |
| tyz3-vt28 | permit | sign-or-awning-permit | building-permit |  | 2026-12 | intake | submitted_date -> complete_date | source-business | inclusive | 4 | 0 | 0 | 0 | 4 |  |  |  |  |  |
| tyz3-vt28 | permit | sign-or-awning-permit | building-permit |  | 2026-12 | city_review | complete_date -> first_comment_date | source-business | inclusive | 4 | 0 | 0 | 0 | 4 |  |  |  |  |  |
| tyz3-vt28 | permit | sign-or-awning-permit | building-permit |  | 2026-12 | applicant_turn | first_comment_date -> resubmitted_date | source-business | inclusive | 4 | 0 | 0 | 0 | 4 |  |  |  |  |  |
| tyz3-vt28 | permit | sign-or-awning-permit | building-permit |  | 2026-12 | payment | fee_due_date -> paid_date | source-business | inclusive | 4 | 0 | 0 | 0 | 4 |  |  |  |  |  |
| tyz3-vt28 | permit | sign-or-awning-permit | building-permit |  | 2026-12 | issuance | paid_date -> issued_date | source-business | inclusive | 4 | 0 | 0 | 0 | 4 |  |  |  |  |  |
| tyz3-vt28 | permit | sign-or-awning-permit | building-permit |  | 2026-12 | total | submitted_date -> issued_date | source-business | inclusive | 4 | 4 | 0 | 0 | 0 | 45.5 | 55.5 | 63.6 | 2 | 0 |
| tyz3-vt28 | permit | sign-or-awning-permit | building-permit |  | 2026-12 | total | submitted_date -> issued_date | source-business | payment-removed | 4 | 0 | 0 | 0 | 4 |  |  |  | 2 |  |
| tyz3-vt28 | permit | sign-or-awning-permit | building-permit |  | 2026-12 | city_only | submitted_date -> issued_date | source-business | inclusive | 4 | 0 | 0 | 0 | 4 |  |  |  |  |  |
| tyz3-vt28 | permit | sign-or-awning-permit | building-permit |  | unassigned | intake | submitted_date -> complete_date | source-business | inclusive | 88 | 0 | 0 | 0 | 88 |  |  |  |  |  |
| tyz3-vt28 | permit | sign-or-awning-permit | building-permit |  | unassigned | city_review | complete_date -> first_comment_date | source-business | inclusive | 88 | 0 | 0 | 0 | 88 |  |  |  |  |  |
| tyz3-vt28 | permit | sign-or-awning-permit | building-permit |  | unassigned | applicant_turn | first_comment_date -> resubmitted_date | source-business | inclusive | 88 | 0 | 0 | 0 | 88 |  |  |  |  |  |
| tyz3-vt28 | permit | sign-or-awning-permit | building-permit |  | unassigned | payment | fee_due_date -> paid_date | source-business | inclusive | 88 | 0 | 0 | 0 | 88 |  |  |  |  |  |
| tyz3-vt28 | permit | sign-or-awning-permit | building-permit |  | unassigned | issuance | paid_date -> issued_date | source-business | inclusive | 88 | 0 | 0 | 0 | 88 |  |  |  |  |  |
| tyz3-vt28 | permit | sign-or-awning-permit | building-permit |  | unassigned | total | submitted_date -> issued_date | source-business | inclusive | 88 | 0 | 0 | 0 | 88 |  |  |  | 2 |  |
| tyz3-vt28 | permit | sign-or-awning-permit | building-permit |  | unassigned | total | submitted_date -> issued_date | source-business | payment-removed | 88 | 0 | 0 | 0 | 88 |  |  |  | 2 |  |
| tyz3-vt28 | permit | sign-or-awning-permit | building-permit |  | unassigned | city_only | submitted_date -> issued_date | source-business | inclusive | 88 | 0 | 0 | 0 | 88 |  |  |  |  |  |
| tyz3-vt28 | preapplication | special-event-intake-form | unknown |  | 2026-02 | other_review | event_start_date -> event_end_date | source-business | inclusive | 24 | 0 | 0 | 0 | 24 |  |  |  |  |  |
| tyz3-vt28 | preapplication | special-event-intake-form | unknown |  | 2026-03 | other_review | event_start_date -> event_end_date | source-business | inclusive | 66 | 0 | 0 | 0 | 66 |  |  |  |  |  |
| tyz3-vt28 | preapplication | special-event-intake-form | unknown |  | 2026-04 | other_review | event_start_date -> event_end_date | source-business | inclusive | 47 | 0 | 0 | 0 | 47 |  |  |  |  |  |
| tyz3-vt28 | preapplication | special-event-intake-form | unknown |  | 2026-05 | other_review | event_start_date -> event_end_date | source-business | inclusive | 84 | 0 | 0 | 0 | 84 |  |  |  |  |  |
| tyz3-vt28 | preapplication | special-event-intake-form | unknown |  | 2026-06 | other_review | event_start_date -> event_end_date | source-business | inclusive | 52 | 0 | 0 | 0 | 52 |  |  |  |  |  |
| tyz3-vt28 | preapplication | special-event-intake-form | unknown |  | 2026-07 | other_review | event_start_date -> event_end_date | source-business | inclusive | 87 | 0 | 0 | 0 | 87 |  |  |  |  |  |
| tyz3-vt28 | preapplication | special-event-intake-form | unknown |  | 2026-08 | other_review | event_start_date -> event_end_date | source-business | inclusive | 58 | 0 | 0 | 0 | 58 |  |  |  |  |  |
| tyz3-vt28 | preapplication | special-event-intake-form | unknown |  | 2026-09 | other_review | event_start_date -> event_end_date | source-business | inclusive | 65 | 0 | 0 | 0 | 65 |  |  |  |  |  |
| tyz3-vt28 | preapplication | special-event-intake-form | unknown |  | 2026-10 | other_review | event_start_date -> event_end_date | source-business | inclusive | 38 | 0 | 0 | 0 | 38 |  |  |  |  |  |
| tyz3-vt28 | preapplication | special-event-intake-form | unknown |  | 2026-11 | other_review | event_start_date -> event_end_date | source-business | inclusive | 17 | 0 | 0 | 0 | 17 |  |  |  |  |  |
| tyz3-vt28 | preapplication | special-event-intake-form | unknown |  | 2026-12 | other_review | event_start_date -> event_end_date | source-business | inclusive | 3 | 0 | 0 | 0 | 3 |  |  |  |  |  |
| tyz3-vt28 | preapplication | special-event-intake-form | unknown |  | unassigned | other_review | event_start_date -> event_end_date | source-business | inclusive | 39 | 0 | 0 | 0 | 39 |  |  |  |  |  |

Physical lines absent after structural parsing 0.
This report measures recorded intervals. Interpretation requires the source definitions and the metric definitions document.
