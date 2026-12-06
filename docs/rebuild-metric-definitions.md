# Shared definitions for rebuild permit figures

Draft for the dashboard teams of the State of California, Los Angeles County, the City of Los Angeles, Malibu and Pasadena · permit-clock · Dec. 6, 2026

Independent open-source project. Not affiliated with or endorsed by the State of California, the County of Los Angeles, the City of Los Angeles, the City of Malibu, the City of Pasadena or any of their departments.

Each team publishes careful figures, and each figure answers its own question. This page proposes a small set of shared definitions so that a reader can set the four side by side. Any team can adopt one item or all of them; nothing here replaces a team's own figures. The [case study](../case-studies/la-fire-rebuild-2025/README.md) explains why it matters, and the [side-by-side report](../reports/la-rebuild-published-figures-2026-12-06.md) lists every figure read on Dec. 6, 2026.

## Five things every figure states

| # | Item | Shared definition | Why |
|---|---|---|---|
| 1 | Clock | The clock starts when a building permit application for the rebuild is received and stops when that permit is issued. A figure that starts at a complete application says so. | The County's average starts at the Recovery Application, its goal at a complete and accurate application. [LAF-004] [LAF-009] |
| 2 | Days | Calendar days, counted as the issue date minus the application date. A business-day figure is labeled as such and names its holiday calendar. | The state page shows calendar days, the County dashboard business days. [LAF-002] [LAF-003] [LAF-005] |
| 3 | Statistic | The median, with the 75th and 90th percentiles, the mean and the number of permits counted. | All four official averages are means; a median answers how long a typical family waits. [LAF-002] [LAF-012] |
| 4 | Permits and items | Durations cover one primary building permit per rebuilt home: single-family homes, duplexes and ADUs, with repairs reported separately. Counts state what one item is: application, permit, parcel, property or address. | One home can need several applications and permits; the counts use different items today. [LAF-003] [LAF-006] [LAF-007] [LAF-008] |
| 5 | Date | Every figure carries the date it describes, next to the number. | Most figures read on Dec. 6, 2026, showed none. [LAF-013] |

## Two parts of the clock

When a figure splits the total into time with the agency and time with the applicant, the two parts add up to the total and use the same day basis. Time with the applicant runs from comments sent to the applicant until the resubmission arrives; all other time between application and issue is time with the agency. The County already publishes both parts in business days. [LAF-003] [LAF-004]

## Combined and republished figures

- A figure that combines areas or jurisdictions says whether it weights each permit or each area. A permit-weighted figure is the recommended default.
- A republished figure keeps the source's date and day basis. If it converts business days to calendar days, it says how.
- A page that collects figures from several teams shows each team's date beside its figures. [LAF-002]

## Open records

Record-level data lets anyone recompute the clock. The minimum is one row per permit with a rebuild flag, the fire, the permit type, the application date and the issue date; no names, addresses or parcel numbers are needed. Today the City of Los Angeles publishes the two dates without a rebuild flag, and Pasadena's public layer has statuses without dates. [LAF-014] [LAF-015]

## How the published figures compare today

| Publisher | Days to permit, as published | Statistic | Days | Starts at | Covers | Date shown |
|---|---|---|---|---|---|---|
| State of California, Rebuilding LA | 217 County, 68 City (78 single-family, duplex, ADU), 274 Malibu, 136 Pasadena | mean | calendar | permit application | not stated | none |
| Los Angeles County dashboard | 157 all, 135 Eaton, 178 Palisades; 30 in review, 127 with applicant | mean | business | County Recovery Application | new residential | Dec. 5, 2026 |
| City of Los Angeles page | counts only | | | | | none |
| City of Malibu dashboard | counts only | | | | | none |
| City of Pasadena page | counts only | | | | | none |
| Governor's release, Nov. 19, 2025 | about 85 across the agencies | mean | not stated | application | rebuilding homes | release date |

Sources and every other figure: [published figures](../data/la-rebuild/published-metrics-2026-12-06.csv) and the [side-by-side report](../reports/la-rebuild-published-figures-2026-12-06.md). [LAF-001] [LAF-002] [LAF-003]

## Check a page with permit-clock

Copy each figure into a table with the columns of the [published-figures contract](../contract/published-metrics.contract.yaml), leave blank what the page does not say, and run:

```sh
permit-clock metrics data/la-rebuild/published-metrics-2026-12-06.csv
```

The report lists the figures side by side and names what each one leaves unstated (rules `PC-100` to `PC-113`). It does not say which figure is right.
