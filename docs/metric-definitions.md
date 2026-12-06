# Permit performance definitions for review

Snapshot Dec. 6, 2026. The Planning data team is invited to correct these field interpretations.

| Measure | Source start → end | Cohort and grain | Goal |
|---|---|---|---|
| OTC issuance | gzxm-jz5j filed_date → issued_date | Issuance month, permit/addendum, OTC flag | Median 1 calendar day |
| In-house issuance | gzxm-jz5j filed_date → issued_date | Issuance month, in-house flag | Steady improvement |
| Completeness letter | abh5-gwaq start_date → end_date | Start month, submission, all outcomes | 75% within 21 calendar days |
| First comments | 5bat-azvb start_date → finish_date, First Review | Start month, department station review | 75% within 30 calendar days |
| Revision response | 5bat-azvb start_date → finish_date, Recheck | Start month, station and round | 75% within 14 calendar days |
| Portal total | tyz3-vt28 submitted_date → permit_issued_date | Issuance month, permit, by type | Median 2 source-business days, type applicability for review |
| Planning review | d4jk-jw33 start_event_date → end_event_date | Project-event grain; review stages use the start month, accepted-to-approved uses the approval (end) month | Corresponding 21/30/14-day thresholds, separate population |

All metrics report n, median, p75, p90 and share within an applicable threshold. Percentiles interpolate at (n - 1) × p. Every row counts errors, source flags and missing endpoints. Duration shares cover completed eligible observations. Source SLA flags can include overdue open reviews. OTC and portal shares provide context for their median goals.

Completeness letters can describe incomplete submissions. Portal completed_date concerns completed work and inspection. Neither establishes application completeness. DataSF does not publish a separate paid timestamp for the legacy issuance observations, so `PC-006` marks a gap in the input, not a payment that did not happen. A station's revision review measures city work after resubmission.

The portable spans use the following endpoints.

| Span | Start → end |
|---|---|
| intake | submitted_date → complete_date |
| city_review | complete_date → first_comment_date |
| applicant_turn | first_comment_date → resubmitted_date |
| payment | fee_due_date → paid_date |
| issuance | paid_date → issued_date |
| total | submitted_date → issued_date |
| city_only | total minus the union of documented applicant_turn and payment intervals |

Both applicant and payment pairs must be documented, including zero-length spans. Multi-cycle applicant exports require an interval extension before city_only can cover all applicant time. This snapshot lacks the payment pair and complete applicant interval, so payment-removed and city-only cells stay blank.

Calendar measures subtract local civil dates. Source-business measures preserve the published duration. Weekday diagnostics use (start, end], excluding weekends and supplied holidays. The city's calendar and inclusivity require confirmation.

The five Shot Clocks and portal median appear on pages 3 and 6 of the April 15 presentation. Field definitions and extraction queries are in the snapshot manifest.

[Official presentation](https://media.api.sf.gov/documents/BIC_Meeting_04-15-26_Item_4b.pdf) · [Source review](source-review.md)
