# March 2026 dashboard comparison

Official reference is the March 1–31 dashboard screenshot in the April 15, 2026 commission presentation, pages 4–5, labeled data through April 9. The local extract was retrieved Dec. 6, 2026. Calendar intervals subtract civil dates at the endpoints named in every row.
The live dashboard required JavaScript verification during review. This archived official reference supplies a same-month comparison.

| Source / route | Stretch | Endpoints | Days | Official median | Local median | Official within target % | Local within target % | Official n | Local n | Error rows | Source flags | Missing |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| gzxm-jz5j / otc | filing_to_issuance | event_start_date -> event_end_date | calendar | 1 | 0 |  |  | 1620 | 1620 | 0 | 0 | 0 |
| gzxm-jz5j / in-house | filing_to_issuance | event_start_date -> event_end_date | calendar | 143 | 141.5 |  |  | 144 | 144 | 0 | 0 | 0 |
| abh5-gwaq /  | completeness_letter | event_start_date -> event_end_date | calendar | 14 | 15 | 99 | 98.82 |  | 170 | 0 | 0 | 0 |
| 5bat-azvb /  | first_comments | event_start_date -> event_end_date | calendar | 9 | 16 | 87 | 71.81 |  | 674 | 22 | 0 | 3 |
| 5bat-azvb /  | revision_response | event_start_date -> event_end_date | calendar | 3 | 4 | 88 | 87.39 |  | 1522 | 0 | 0 | 5 |
| d4jk-jw33 /  | planning_approval | event_start_date -> event_end_date | calendar | 167 | 162 |  |  | 52 | 53 | 0 | 0 | 0 |

The edition dates differ. Local calendar measures subtract civil dates, while published source measures can use another inclusive or time-of-day convention. Local duration shares exclude open reviews, error rows and source-flagged events. Source SLA flags can include overdue open reviews. Review station filters, source corrections and dashboard transformations also require alignment. The observed differences remain unreconciled pending the team's query and calendar definitions.
The OTC row has the same count in both editions, while its median differs. A matching count alone does not establish identical records or arithmetic.
Payment-removed comparisons remain blank because fee due and paid dates are absent. The historical portal figures reported as of April 9 cannot be reconstructed exactly from a live December edition. No historical portal rate is inferred.

Official reference https://media.api.sf.gov/documents/BIC_Meeting_04-15-26_Item_4b.pdf
Current dashboard https://www.sf.gov/permit-performance-metrics
