# Two days, two clocks

Independent open-source project. Not affiliated with or endorsed by the City and County of San Francisco or any of its departments, including PermitSF, the Planning Department, the Department of Building Inspection and DataSF, or by OpenGov.

San Francisco publishes a way to ask a precise question about a permit. Which two events does its processing time connect? In an April 15, 2026, commission presentation, the city's goals included a median of one calendar day for over-the-counter building permits and a separate portal goal expressed in business days. Reading either number requires its endpoints and population. [SF-001] [SF-002]

That distinction guides permit-clock, a free reference package that reads public permit dates, checks each observation and labels each measured interval. Its first snapshot draws on five DataSF datasets. The city has already done the work of publishing those records and describing their fields. The package gives readers a repeatable way to examine the definitions alongside the results. [SF-004] [SF-008]

## The goals follow different events

The April presentation lists five building permit measures. Over-the-counter issuance has a median target of one calendar day. Completeness letters, first comments and responses to revisions have thresholds of 21, 30 and 14 calendar days, with a goal of 75% within each threshold. In-house issuance calls for steady improvement. [SF-001]

The same presentation describes a portal building-permit target of two business days at the median. A median summarizes the middle of a measured population. A share within two days answers another question about that population. permit-clock prints both where the fields support them and identifies the share as context for a median goal. [SF-002] [SF-008]

The underlying records also begin at different events. The legacy issuance dataset describes filing as confirmation that an application is complete and filing fees have been paid. Its endpoint includes receipt of issuance fees. The portal dataset instead carries submission and permit issuance dates. A station review measures one department's review step. [SF-005] [SF-007]

## What the public extract shows

For permits issued through the portal in November 2026, the Dec. 6 extract contains 2,953 measured permit observations. Their published submission-to-issuance business-day field has a median of one day. About 74.06% fall within two source-business days. This calculation pools the available permit types, excludes the special-event intake-form population and uses issuance month. It includes the full recorded interval and makes no payment subtraction. [SF-013]

A recent review cohort needs another caution. Among first reviews starting in November, 244 observations have usable completed intervals after 21 error rows are excluded. Another 361 lack an endpoint. The completed observations have a median of seven calendar days from review start to finish. That median describes the completed subset at extraction. Later completions can change it. [SF-014]

The package also compares March 2026 with the official dashboard screenshots in the April commission presentation. The screenshots show 1,620 OTC issuances and a median of one calendar day. The December extract contains the same count for that month, while civil-date subtraction yields a median of zero days between filing and issuance. Both editions and the arithmetic are identified in the comparison. [SF-003] [SF-010]

Several review results differ as well. The comparison retains those differences for review. The extract is newer, local duration shares use completed eligible observations, and the source's deadline flags can include overdue open reviews. Reconciliation requires the dashboard's filters, date arithmetic and edition. A matching row count alone cannot establish that the underlying records match. [SF-006] [SF-010]

## Where the payment clock stays open

The published schemas provide no fee-due and paid timestamp pair for these observations. The payment interval therefore remains blank. The same applies to the version that removes payment time and to a complete city-only interval. An issuance date by itself does not establish when the applicant paid. [SF-007] [SF-008]

Two other field distinctions matter. A completeness letter can tell an applicant that a submission is incomplete. The portal's completed_date concerns work completed and inspected. Neither supplies the missing application-complete milestone. The tool preserves a separate completeness-letter interval and keeps intake-to-complete open. [SF-006] [SF-007]

## A definition the team can review

Each report names its two dates, calendar or source-business day basis, month, measured count and exclusions. Source populations remain separate. Error rows and source-flagged Planning observations are set aside, with physical CSV lines retained for correction. A review interval can cover one station or one round, so adding observations across datasets would require documented links and compatible grains. [SF-005] [SF-008]

The immediate invitation is small. Try the package and tell us which field interpretation needs correction. The one-page definitions can be reused, and the code is available under Apache 2.0. Source data retain their published terms. The city team can use the package to document a measurement before deciding how to present it. [SF-008] [SF-009]

Philipp Gandolfi · philipp.gandolfi@gmail.com
