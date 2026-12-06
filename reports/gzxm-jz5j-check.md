# Permit date checks

File `gzxm-jz5j-normalized.csv`, cutoff 2026-12-06.
Input records 35,513, error rows 0.

## Findings by rule

| Rule | Severity | Field | Lines | First line | Last line | Example |
|---|---|---|---:|---:|---:|---|
| `PC-006` | warning | `paid_date` | 35,513 | 3 | 35515 | No separate payment date is present |

## Findings by line

| Physical line | Rule | Severity | Field | Detail |
|---|---|---|---|---|
| 3 | `PC-006` | warning | `paid_date` | No separate payment date is present |
| 4 | `PC-006` | warning | `paid_date` | No separate payment date is present |
| 5 | `PC-006` | warning | `paid_date` | No separate payment date is present |
| 6 | `PC-006` | warning | `paid_date` | No separate payment date is present |
| 7 | `PC-006` | warning | `paid_date` | No separate payment date is present |
| 8 | `PC-006` | warning | `paid_date` | No separate payment date is present |
| 9 | `PC-006` | warning | `paid_date` | No separate payment date is present |
| 10 | `PC-006` | warning | `paid_date` | No separate payment date is present |
| 11 | `PC-006` | warning | `paid_date` | No separate payment date is present |
| 12 | `PC-006` | warning | `paid_date` | No separate payment date is present |
| 13 | `PC-006` | warning | `paid_date` | No separate payment date is present |
| 14 | `PC-006` | warning | `paid_date` | No separate payment date is present |
| 15 | `PC-006` | warning | `paid_date` | No separate payment date is present |
| 16 | `PC-006` | warning | `paid_date` | No separate payment date is present |
| 17 | `PC-006` | warning | `paid_date` | No separate payment date is present |
| 18 | `PC-006` | warning | `paid_date` | No separate payment date is present |
| 19 | `PC-006` | warning | `paid_date` | No separate payment date is present |
| 20 | `PC-006` | warning | `paid_date` | No separate payment date is present |
| 21 | `PC-006` | warning | `paid_date` | No separate payment date is present |
| 22 | `PC-006` | warning | `paid_date` | No separate payment date is present |

Not listed: 35,493 further lines whose finding repeats one shown above word for word; each appears at most 20 times. `permit-clock check FILE --all-lines` lists every line.

All duplicate occurrences and error rows are excluded from measures.
Source-flagged observations are counted separately and excluded.
