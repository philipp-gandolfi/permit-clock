# Permit date checks

File `gzxm-jz5j-normalized.csv`, cutoff 2026-12-06.
Input records 35,513, error rows 0.

## Findings by rule

| Rule | Severity | Field | Lines | First line | Last line | Example |
|---|---|---|---:|---:|---:|---|
| `PC-006` | warning | `paid_date` | 35,513 | 3 | 35515 | No separate payment date in the input; not evidence of nonpayment |

## Findings by line

| Physical line | Rule | Severity | Field | Detail |
|---|---|---|---|---|
| 3 | `PC-006` | warning | `paid_date` | No separate payment date in the input; not evidence of nonpayment |
| 4 | `PC-006` | warning | `paid_date` | No separate payment date in the input; not evidence of nonpayment |
| 5 | `PC-006` | warning | `paid_date` | No separate payment date in the input; not evidence of nonpayment |
| 6 | `PC-006` | warning | `paid_date` | No separate payment date in the input; not evidence of nonpayment |
| 7 | `PC-006` | warning | `paid_date` | No separate payment date in the input; not evidence of nonpayment |
| 8 | `PC-006` | warning | `paid_date` | No separate payment date in the input; not evidence of nonpayment |
| 9 | `PC-006` | warning | `paid_date` | No separate payment date in the input; not evidence of nonpayment |
| 10 | `PC-006` | warning | `paid_date` | No separate payment date in the input; not evidence of nonpayment |
| 11 | `PC-006` | warning | `paid_date` | No separate payment date in the input; not evidence of nonpayment |
| 12 | `PC-006` | warning | `paid_date` | No separate payment date in the input; not evidence of nonpayment |
| 13 | `PC-006` | warning | `paid_date` | No separate payment date in the input; not evidence of nonpayment |
| 14 | `PC-006` | warning | `paid_date` | No separate payment date in the input; not evidence of nonpayment |
| 15 | `PC-006` | warning | `paid_date` | No separate payment date in the input; not evidence of nonpayment |
| 16 | `PC-006` | warning | `paid_date` | No separate payment date in the input; not evidence of nonpayment |
| 17 | `PC-006` | warning | `paid_date` | No separate payment date in the input; not evidence of nonpayment |
| 18 | `PC-006` | warning | `paid_date` | No separate payment date in the input; not evidence of nonpayment |
| 19 | `PC-006` | warning | `paid_date` | No separate payment date in the input; not evidence of nonpayment |
| 20 | `PC-006` | warning | `paid_date` | No separate payment date in the input; not evidence of nonpayment |
| 21 | `PC-006` | warning | `paid_date` | No separate payment date in the input; not evidence of nonpayment |
| 22 | `PC-006` | warning | `paid_date` | No separate payment date in the input; not evidence of nonpayment |

Not listed: 35,493 further lines whose finding repeats one shown above word for word; each appears at most 20 times. `permit-clock check FILE --all-lines` lists every line.

All duplicate occurrences and error rows are excluded from measures.
Source-flagged observations are counted separately and excluded.
