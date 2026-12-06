# Contributing

Thank you for taking a look.

- **Questions and problems:** open an issue with one of the forms. To measure your own permit records, use *Use it with your data*.
- **Corrections:** give the official source URL, the dataset ID, the snapshot and the physical CSV line, or the claim ID in square brackets.
- **Changes:** open a pull request against `main`. Every change goes through a pull request, the required checks and a review by the owner.
- **Data:** only public or synthetic data. Synthetic records are marked SYNTHETIC. Never post names, addresses, parcel IDs or documents with personal data.
- **New jurisdictions:** a new city adds a source adapter in `src/permit_clock/profiles/` and keeps the observation contract portable. Rules `PC-100` to `PC-113` check published figures; rules from `PC-200` on are reserved for the next jurisdiction profile.
- **Published figures:** copy a figure exactly as the page shows it, leave blank what the page does not say, and give the date you read it. Only aggregates; no addresses, parcel numbers or names.
- **AI assistance:** say in the pull request which model built the change and which one reviewed it. Acceptance is the same for everyone: the tests.

## Run the checks

```sh
python3 -m venv .venv && . .venv/bin/activate
pip install -e ".[test]" ruff==0.16.9 mypy==2.4.1
ruff check . && ruff format --check .
mypy
pytest -q
python scripts/build_reports.py --check
```

The last command rebuilds every report and table from the snapshot in `data/sf/` and compares them with the files in the repository.
