# permit-clock

[![tests](https://github.com/philipp-gandolfi/permit-clock/actions/workflows/tests.yml/badge.svg)](https://github.com/philipp-gandolfi/permit-clock/actions/workflows/tests.yml)

**Every permit has a clock. permit-clock checks the dates behind a city's permit data line by line and measures each stretch from application to issuance, with a label that says what it measures.**

Independent open-source project. Not affiliated with or endorsed by the City and County of San Francisco or any of its departments, including PermitSF, the Planning Department, the Department of Building Inspection and DataSF, or by OpenGov.

Status: `alpha` · Apache 2.0 · Python 3.11–3.13 · Standard library at runtime · Public DataSF data, snapshot of December 6, 2026

**In your browser, no install:** [the monthly tables for San Francisco](https://philipp-gandolfi.github.io/permit-clock/).

## Try it in five minutes

[![Open in GitHub Codespaces](https://github.com/codespaces/badge.svg)](https://codespaces.new/philipp-gandolfi/permit-clock?quickstart=1)

**No install:** open a codespace, wait until the terminal is ready (about two minutes), then run the commands below from `permit-clock contract` on. A codespace runs on the free monthly hours of your own GitHub account.

With Python 3.11–3.13:

```sh
git clone https://github.com/philipp-gandolfi/permit-clock
cd permit-clock
python -m venv .venv
. .venv/bin/activate      # Windows: .venv\Scripts\activate
python -m pip install -e .
permit-clock contract
permit-clock check data/sf/2026-12-06/tyz3-vt28-normalized.csv
permit-clock measure data/sf/2026-12-06/tyz3-vt28-normalized.csv --days source-business
python scripts/build_reports.py --check
```

Read the results without installing Python: [the monthly tables online](https://philipp-gandolfi.github.io/permit-clock/), or [docs/index.html](docs/index.html) opened locally.

## What you will see

The [dated snapshot](data/sf/2026-12-06/) contains allowlisted columns from five public datasets. [Coverage](reports/coverage.md) counts errors and source flags. The [monthly summary](reports/monthly-summary.csv) pools types within each source and route. Dataset reports keep permit types and reviewing departments separate. [SF-004] [SF-005]

Each metric row names its endpoints, cohort month, day basis, measured count, errors, source flags, missing observations, median, 75th and 90th percentiles, and share within a documented threshold. Counts describe observations at the source grain. A review station can contribute several rows for one permit. [SF-005] [SF-008]

A completeness letter may request more information. The portal's work-completion date describes completed work and inspection. Neither field establishes the date an application became complete. Payment intervals remain open because the public schemas supply no fee-due and paid date pair. [SF-006] [SF-007]

## Why this exists

San Francisco's April 15, 2026 presentation distinguishes five Shot Clocks. OTC issuance has a median target of one calendar day. Completeness letters, first comments and responses to revisions have 21-, 30- and 14-calendar-day thresholds, with 75% share targets. In-house issuance calls for steady improvement. The portal presentation separately describes a median target of two business days. [SF-001] [SF-002]

The city makes the underlying measurement datasets public. permit-clock turns their definitions into a portable, testable observation contract. The [case study](case-studies/san-francisco-2026/README.md) and [claims ledger](case-studies/san-francisco-2026/claims-ledger.md) explain the evidence and limits. [SF-004] [SF-008]

## The data contract

One row describes a permit or a review observation, identified by jurisdiction, source and record key. Cross-system links require documented keys and compatible grains. The SF profile makes no cross-dataset joins. [SF-008]

| Fields | Meaning |
|---|---|
| record_id, jurisdiction, source_id | Source-scoped observation identity and provenance |
| observation, permit_type, permit_family, route | Grain, source type, group and OTC/in-house category |
| event_start_date, event_end_date, event_basis | A source's documented review or filing interval |
| submitted_date, complete_date, first_comment_date, resubmitted_date | Optional permit milestones with distinct meanings |
| fee_due_date, paid_date, issued_date | Optional payment and issuance milestones |
| payment_required, source_excluded | Explicit payment requirement and source quality flag |
| source_business_days | Publisher's business-day duration for the matching endpoints |

See [the contract](contract/permit-clock.contract.yaml), [single-row JSON Schema](contract/permit-clock.schema.json) and [SF mapping](src/permit_clock/profiles/sf.py). Blank optional dates remain blank. Preamble metadata requires an extraction cutoff. Code checks sequences and all duplicate occurrences. Date values use source civil dates. [SF-008]

| Rule | Severity | What check reports |
|---|---|---|
| `PC-001` | error | A required value is missing or a value cannot be read |
| `PC-002` | error | Dates run backward |
| `PC-003` | error | A record key appears more than once |
| `PC-004` | error | An event date is after the extraction cutoff |
| `PC-005` | error | Payment precedes the fee due event |
| `PC-006` | warning | The input lacks a separate payment date for an issued observation |
| `PC-007` | info | Permit type is unknown |
| `PC-008` | warning | The source flags this observation for exclusion |
| `PC-009` | error | A published business-day duration is negative |

Rules `PC-100` to `PC-113` check published figures (see the Los Angeles section below); rules from `PC-200` onward are reserved for the next jurisdiction profile. A test keeps all titles identical in code, contract and these tables. CSV input uses strict parsing and preserves physical starting lines. [SF-008]

## Los Angeles: same fire, four clocks

Families who lost homes in the January 2025 fires apply to Los Angeles County, the City of Los Angeles, Malibu or Pasadena for the permit to rebuild. Each publishes its own figures, and the state shows them side by side. They use different day bases, starting events, counting units and dates. [LAF-002] [LAF-003] [LAF-005]

Independent open-source project. Not affiliated with or endorsed by the State of California, the County of Los Angeles, the City of Los Angeles, the City of Malibu, the City of Pasadena or any of their departments.

Record-level rebuild data with dates is not open for all four, so permit-clock records the published figures themselves: 62 figures read on Dec. 6, 2026, each with the statistic, day basis, start and end events, the permits it covers, what one counted item is, its date and its source. Only aggregates, no addresses, parcel numbers or names. [LAF-013] [LAF-014]

```sh
permit-clock metrics data/la-rebuild/published-metrics-2026-12-06.csv
```

- [Side-by-side report](reports/la-rebuild-published-figures-2026-12-06.md): every figure, one table per measure, with the rules that apply.
- [Shared definitions](docs/rebuild-metric-definitions.md): five things every figure can state, offered to the five dashboard teams.
- [Case study: Same fire, four clocks](case-studies/la-fire-rebuild-2025/README.md) and its [claims ledger](case-studies/la-fire-rebuild-2025/claims-ledger.md).
- [Published-figures contract](contract/published-metrics.contract.yaml) and [single-row JSON Schema](contract/published-metric.schema.json); the vocabulary is in the [Los Angeles profile](src/permit_clock/profiles/la_rebuild.py).

| Rule | Severity | What metrics reports |
|---|---|---|
| `PC-100` | error | A figure is missing a required value or a value cannot be read |
| `PC-101` | error | A figure ID appears more than once |
| `PC-102` | warning | A duration does not state its day basis |
| `PC-103` | warning | A duration does not state whether it is a mean or a median |
| `PC-104` | warning | A duration does not state its start and end events |
| `PC-105` | warning | A figure does not state which permits it covers |
| `PC-106` | warning | A figure does not state its as-of date |
| `PC-107` | info | A count does not state what one counted item is |
| `PC-108` | warning | Figures shown side by side mix means and medians |
| `PC-109` | warning | Figures shown side by side mix calendar and business days |
| `PC-110` | warning | Figures shown side by side cover different permits |
| `PC-111` | warning | A republished figure uses a different day basis or unit than its source |
| `PC-112` | info | A republished figure differs in value or date from its source |
| `PC-113` | info | A republished figure does not appear on the source it names |

Figures shown side by side share a `comparison` token. A republished figure names its source in `reported_by` and is compared with that publisher's figures for the same jurisdiction, area and measure. A difference names what differs; it does not say which figure is right.

## Commands

| Command | Result |
|---|---|
| permit-clock check FILE | Line-numbered checks; a finding repeated word for word appears at most 20 times, --all-lines lists every line, --report PATH writes Markdown |
| permit-clock measure FILE | Calendar-day measures with endpoints and coverage |
| permit-clock measure FILE --days source-business | Publisher's business-day field, with unsupported stretches left blank |
| permit-clock measure FILE --days weekdays --holidays FILE | Separate weekday diagnostic, one holiday ISO date per line |
| permit-clock metrics FILE | Published figures side by side with rules PC-100 to PC-113, --report PATH writes Markdown |
| permit-clock contract | Numbered rules and severities |
| python scripts/fetch_sf.py --as-of YYYY-MM-DD | New dated allowlisted snapshot, existing directory protected |
| python scripts/build_reports.py --snapshot PATH | Rebuild reports and static monthly tables |
| python scripts/build_reports.py --check | Compare generated files with checked-in outputs |

Exit status is 0 without validation errors, 1 with errors and 2 for unreadable input or invalid commands. Measurement still prints eligible observations on status 1. Open permits stay in an unassigned cohort. Review months use start dates, issuance months use end dates. Percentiles use linear interpolation at (n - 1) × p. [SF-008]

## Honest limits

- The [dashboard comparison](reports/dashboard-comparison.md) uses the official March 2026 screenshots published April 15. The live dashboard required JavaScript verification during this review. Current extract values can differ from the April edition. [SF-003] [SF-010]
- Day subtraction uses civil date boundaries. Published business-day fields retain the city's method, whose calendar and inclusivity are unverified. Payment-removed variants require actual fee-due and payment timestamps. Calendar-day figures and business-day figures have distinct labels. [SF-007] [SF-008]
- Review shares cover completed eligible observations. The source SLA flags also account for some overdue open reviews. The metadata contains inconsistent wording about one completeness flag, documented in the source review. [SF-006]
- Applicant-turn, payment, paid-to-issued and city-only spans remain unmeasured in this snapshot. A completeness-letter interval is reported separately from intake-to-complete. [SF-007] [SF-008]
- Repeated review rounds and several stations are distinct observations. The source's Planning quality flags are excluded. No cause or responsibility follows from an elapsed interval. [SF-005] [SF-008]
- API pagination checks row counts before and after extraction. Live edits can occur while row counts remain unchanged. The snapshot records selection queries and source update times. December 2026 is partial. [SF-008]
- The two-business-day portal median and the OTC one-calendar-day median have different source populations. A share within those thresholds supplies context. The package does not turn a median target into a requirement for every permit. [SF-001] [SF-002]
- This package supplies process measurements. The [source review](docs/source-review.md) records unresolved source and contract questions. Legal interpretation requires the original text. [SF-011]
- Los Angeles figures are transcribed from dashboards and a release as displayed on Dec. 6, 2026; they change daily, and most show no date. permit-clock does not recompute them, and blank cells mean the source does not say. [LAF-002] [LAF-013]

## License and citation

Code and original documentation are Apache 2.0. See [LICENSE](LICENSE), [NOTICE](NOTICE) and [CITATION.cff](CITATION.cff). Each of the five source datasets declared PDDL at retrieval. The source terms apply to source data and include availability and accuracy limits. The [source register](data/sources.csv) preserves publisher, URL and access date. [SF-004] [SF-009]

Philipp Gandolfi · philipp.gandolfi@gmail.com
