# Security and data

permit-clock reads local CSV files and does not send data anywhere. Only `scripts/fetch_sf.py` goes online, and only to an allowlist of public DataSF endpoints.

- **Report a vulnerability privately** in the Security tab of this repository (*Report a vulnerability*) or by email to philipp.gandolfi@gmail.com. Include a minimal example with SYNTHETIC records. You will get an answer within a week.
- **Never post real data.** Issues, pull requests and discussions are public. Do not attach private permit records, authentication tokens or personal information such as names, addresses or parcel numbers. Corrections to public data belong in the issue form *A fact, date or definition is wrong*.
- **Check a release before you use it.** From the first release on, every release file carries signed build provenance. Verify a download with `gh attestation verify <file> --repo philipp-gandolfi/permit-clock`.
