# Permit date checks

File `d4jk-jw33-normalized.csv`, cutoff 2026-12-06.
Input records 4,697, error rows 209.

## Findings by rule

| Rule | Severity | Field | Lines | First line | Last line | Example |
|---|---|---|---:|---:|---:|---|
| `PC-001` | error | `event_start_date` | 182 | 686 | 4699 | Expected a contract value |
| `PC-002` | error | `event_end_date` | 13 | 117 | 3321 | 2025-05-02 precedes event_start_date (2025-09-15) |
| `PC-003` | error | `record_id` | 14 | 585 | 4463 | Each occurrence of the key is excluded |
| `PC-008` | warning | `source_excluded` | 82 | 343 | 4410 | Excluded from duration statistics |

## Findings by line

| Physical line | Rule | Severity | Field | Detail |
|---|---|---|---|---|
| 117 | `PC-002` | error | `event_end_date` | 2025-05-02 precedes event_start_date (2025-09-15) |
| 343 | `PC-008` | warning | `source_excluded` | Excluded from duration statistics |
| 380 | `PC-008` | warning | `source_excluded` | Excluded from duration statistics |
| 424 | `PC-002` | error | `event_end_date` | 2025-06-18 precedes event_start_date (2025-07-02) |
| 455 | `PC-008` | warning | `source_excluded` | Excluded from duration statistics |
| 532 | `PC-008` | warning | `source_excluded` | Excluded from duration statistics |
| 533 | `PC-008` | warning | `source_excluded` | Excluded from duration statistics |
| 534 | `PC-008` | warning | `source_excluded` | Excluded from duration statistics |
| 584 | `PC-008` | warning | `source_excluded` | Excluded from duration statistics |
| 585 | `PC-003` | error | `record_id` | Each occurrence of the key is excluded |
| 586 | `PC-003` | error | `record_id` | Each occurrence of the key is excluded |
| 606 | `PC-008` | warning | `source_excluded` | Excluded from duration statistics |
| 626 | `PC-008` | warning | `source_excluded` | Excluded from duration statistics |
| 668 | `PC-002` | error | `event_end_date` | 2025-01-14 precedes event_start_date (2025-06-11) |
| 686 | `PC-001` | error | `event_start_date` | Expected a contract value |
| 708 | `PC-008` | warning | `source_excluded` | Excluded from duration statistics |
| 745 | `PC-001` | error | `event_start_date` | Expected a contract value |
| 753 | `PC-001` | error | `event_start_date` | Expected a contract value |
| 824 | `PC-001` | error | `event_start_date` | Expected a contract value |
| 869 | `PC-008` | warning | `source_excluded` | Excluded from duration statistics |
| 949 | `PC-008` | warning | `source_excluded` | Excluded from duration statistics |
| 950 | `PC-008` | warning | `source_excluded` | Excluded from duration statistics |
| 968 | `PC-008` | warning | `source_excluded` | Excluded from duration statistics |
| 1027 | `PC-001` | error | `event_start_date` | Expected a contract value |
| 1037 | `PC-001` | error | `event_start_date` | Expected a contract value |
| 1123 | `PC-002` | error | `event_end_date` | 2025-08-27 precedes event_start_date (2026-05-28) |
| 1123 | `PC-008` | warning | `source_excluded` | Excluded from duration statistics |
| 1204 | `PC-008` | warning | `source_excluded` | Excluded from duration statistics |
| 1217 | `PC-008` | warning | `source_excluded` | Excluded from duration statistics |
| 1260 | `PC-001` | error | `event_start_date` | Expected a contract value |
| 1285 | `PC-008` | warning | `source_excluded` | Excluded from duration statistics |
| 1294 | `PC-003` | error | `record_id` | Each occurrence of the key is excluded |
| 1295 | `PC-003` | error | `record_id` | Each occurrence of the key is excluded |
| 1296 | `PC-003` | error | `record_id` | Each occurrence of the key is excluded |
| 1297 | `PC-003` | error | `record_id` | Each occurrence of the key is excluded |
| 1331 | `PC-008` | warning | `source_excluded` | Excluded from duration statistics |
| 1334 | `PC-003` | error | `record_id` | Each occurrence of the key is excluded |
| 1335 | `PC-003` | error | `record_id` | Each occurrence of the key is excluded |
| 1336 | `PC-003` | error | `record_id` | Each occurrence of the key is excluded |
| 1337 | `PC-003` | error | `record_id` | Each occurrence of the key is excluded |
| 1378 | `PC-002` | error | `event_end_date` | 2025-08-26 precedes event_start_date (2025-09-06) |
| 1378 | `PC-008` | warning | `source_excluded` | Excluded from duration statistics |
| 1438 | `PC-001` | error | `event_start_date` | Expected a contract value |
| 1612 | `PC-002` | error | `event_end_date` | 2025-08-27 precedes event_start_date (2025-09-08) |
| 1613 | `PC-002` | error | `event_end_date` | 2025-09-15 precedes event_start_date (2025-09-30) |
| 1665 | `PC-002` | error | `event_end_date` | 2025-09-10 precedes event_start_date (2025-10-16) |
| 1686 | `PC-001` | error | `event_start_date` | Expected a contract value |
| 1707 | `PC-001` | error | `event_start_date` | Expected a contract value |
| 1745 | `PC-001` | error | `event_start_date` | Expected a contract value |
| 1747 | `PC-001` | error | `event_start_date` | Expected a contract value |
| 1749 | `PC-001` | error | `event_start_date` | Expected a contract value |
| 1751 | `PC-001` | error | `event_start_date` | Expected a contract value |
| 1841 | `PC-001` | error | `event_start_date` | Expected a contract value |
| 1877 | `PC-002` | error | `event_end_date` | 2025-10-29 precedes event_start_date (2026-01-09) |
| 1908 | `PC-001` | error | `event_start_date` | Expected a contract value |
| 1946 | `PC-001` | error | `event_start_date` | Expected a contract value |
| 2142 | `PC-001` | error | `event_start_date` | Expected a contract value |
| 2154 | `PC-001` | error | `event_start_date` | Expected a contract value |
| 2183 | `PC-001` | error | `event_start_date` | Expected a contract value |
| 2690 | `PC-002` | error | `event_end_date` | 2026-09-01 precedes event_start_date (2026-10-15) |
| 3121 | `PC-002` | error | `event_end_date` | 2026-10-07 precedes event_start_date (2026-10-26) |
| 3129 | `PC-002` | error | `event_end_date` | 2026-04-03 precedes event_start_date (2026-07-27) |
| 3321 | `PC-002` | error | `event_end_date` | 2026-09-09 precedes event_start_date (2026-11-10) |
| 4460 | `PC-003` | error | `record_id` | Each occurrence of the key is excluded |
| 4461 | `PC-003` | error | `record_id` | Each occurrence of the key is excluded |
| 4462 | `PC-003` | error | `record_id` | Each occurrence of the key is excluded |
| 4463 | `PC-003` | error | `record_id` | Each occurrence of the key is excluded |

Not listed: 224 further lines whose finding repeats one shown above word for word; each appears at most 20 times. `permit-clock check FILE --all-lines` lists every line.

All duplicate occurrences and error rows are excluded from measures.
Source-flagged observations are counted separately and excluded.
