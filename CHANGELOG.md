# Changelog

## 0.2.0 (2026-12-06)

Los Angeles, after the January 2025 fires.

- `permit-clock metrics`: a contract for published figures (YAML and a JSON Schema for single rows) and the checks `PC-100` to `PC-113`. They name what a figure leaves unstated (day basis, mean or median, start and end events, which permits, what one item is, as-of date), where figures shown side by side are not alike, and where a republished figure differs from its source.
- 62 figures from the dashboards of the state, Los Angeles County, the City of Los Angeles, Malibu and Pasadena and from a governor's release, read Dec. 6, 2026, with their side-by-side report; aggregates only.
- Shared definitions for rebuild permit figures, offered to the five dashboard teams, and the case study "Same fire, four clocks" with its claims ledger.
- Rules from `PC-200` on are reserved for the next jurisdiction profile.

## 0.1.0

First version, San Francisco.

- Line-numbered date checks `PC-001` to `PC-009` with a data contract in YAML and a JSON Schema for single rows.
- Profiles for five DataSF datasets, a dated snapshot of their allowlisted columns (2026-12-06) and a fetch script that writes new snapshots without overwriting old ones.
- Monthly measures by stretch with endpoints, day basis, counts, exclusions, median, 75th and 90th percentiles and the share within a documented threshold.
- Static monthly tables in `docs/index.html`, a source register, a comparison with the official March 2026 dashboard edition and a case study with a claims ledger.
- Check reports list repeated findings once with their count; `permit-clock check --all-lines` lists every line.
- A report destination that names an input file, directly, through a symlink or through a hard link, is refused with exit status 2; the input stays unchanged.
- `PC-006` says what it is: the input lacks a separate payment date. It is not evidence of nonpayment.
