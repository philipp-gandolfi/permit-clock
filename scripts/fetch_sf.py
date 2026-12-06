"""Fetch allowlisted public columns, then atomically create a dated snapshot."""

import argparse
import csv
import hashlib
import json
import os
import shutil
import sys
import tempfile
import time
from datetime import date, timedelta
from pathlib import Path
from typing import Any
from urllib.parse import urlencode
from urllib.request import Request, urlopen

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from permit_clock.contract import FIELDS, InputError, iso_date  # noqa: E402
from permit_clock.profiles.sf import BASE, DATASETS, normalize  # noqa: E402


def get_json(url: str) -> Any:
    headers = {"User-Agent": "permit-clock/0.1.0 (public data research)"}
    app_token = os.environ.get("SOCRATA_APP_TOKEN")
    if app_token:
        headers["X-App-Token"] = app_token
    for attempt in range(3):
        try:
            with urlopen(Request(url, headers=headers), timeout=90) as response:
                return json.load(response)
        except (OSError, ValueError):
            if attempt == 2:
                raise
            time.sleep(2**attempt)
    raise RuntimeError("unreachable")


def fetch(destination: Path, as_of: date, since: date) -> None:
    if destination.exists():
        raise InputError(f"{destination} already exists, choose a new snapshot directory")
    destination.parent.mkdir(parents=True, exist_ok=True)
    staging = Path(tempfile.mkdtemp(prefix="permit-fetch-", dir=destination.parent))
    manifest: dict[str, Any] = {
        "as_of": as_of.isoformat(),
        "since": since.isoformat(),
        "datasets": [],
        "date_basis": "Source floating timestamps, source local civil date, no UTC conversion",
        "limits": "Live API pagination is not a transactional historical snapshot",
    }
    try:
        for dataset, config in DATASETS.items():
            metadata = get_json(f"{BASE}/api/views/{dataset}.json")
            if metadata.get("licenseId") != "PDDL":
                raise InputError(f"{dataset} license changed, review its terms before reuse")
            fields = config["fields"].split(",")
            definitions = {
                col["fieldName"]: {
                    "type": col["dataTypeName"],
                    "description": col.get("description", ""),
                }
                for col in metadata["columns"]
                if col["fieldName"] in fields
            }
            if set(definitions) != set(fields):
                raise InputError(f"{dataset} selected columns changed")
            where = config["where"].format(
                since=since.isoformat(), until=(as_of + timedelta(days=1)).isoformat()
            )
            count_query = urlencode({"$select": "count(*)", "$where": where})
            count_url = f"{BASE}/resource/{dataset}.json?{count_query}"
            count_before = int(get_json(count_url)[0]["count"])
            rows: list[dict[str, str]] = []
            offset = 0
            while True:
                query = urlencode(
                    {
                        "$select": config["fields"],
                        "$where": where,
                        "$order": config["order"],
                        "$limit": "10000",
                        "$offset": str(offset),
                    }
                )
                page = get_json(f"{BASE}/resource/{dataset}.json?{query}")
                if not isinstance(page, list):
                    raise InputError(f"{dataset} returned a non-tabular result")
                rows.extend({key: str(value) for key, value in item.items()} for item in page)
                if len(page) < 10000:
                    break
                offset += len(page)
            count_after = int(get_json(f"{BASE}/resource/{dataset}.json?{count_query}")[0]["count"])
            if count_before != count_after or len(rows) != count_after:
                raise InputError(f"{dataset} changed during pagination, retry the fetch")
            raw_path = staging / f"{dataset}.csv"
            with raw_path.open("w", newline="", encoding="utf-8") as stream:
                writer = csv.DictWriter(stream, fieldnames=fields, lineterminator="\n")
                writer.writeheader()
                writer.writerows(rows)
            with (staging / f"{dataset}-normalized.csv").open(
                "w", newline="", encoding="utf-8"
            ) as stream:
                stream.write(f"# as_of: {as_of.isoformat()}\n")
                writer = csv.DictWriter(stream, fieldnames=FIELDS, lineterminator="\n")
                writer.writeheader()
                writer.writerows(normalize(dataset, raw) for raw in rows)
            manifest["datasets"].append(
                {
                    "source_id": dataset,
                    "rows": len(rows),
                    "where": where,
                    "selected_fields": fields,
                    "columns": definitions,
                    "license": metadata["license"],
                    "license_id": metadata["licenseId"],
                    "source_url": f"{BASE}/d/{dataset}",
                    "terms_url": f"{BASE}/terms-of-use",
                    "metadata_url": f"{BASE}/api/views/{dataset}.json",
                    "rows_updated_at": metadata.get("rowsUpdatedAt"),
                    "raw_sha256": hashlib.sha256(raw_path.read_bytes()).hexdigest(),
                }
            )
            print(f"{dataset}: {len(rows):,} rows")
        (staging / "manifest.json").write_text(
            json.dumps(manifest, indent=2) + "\n", encoding="utf-8"
        )
        staging.rename(destination)
    except BaseException:
        shutil.rmtree(staging)
        raise


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--as-of", default=date.today().isoformat())
    parser.add_argument("--since", default="2025-04-01")
    parser.add_argument("--destination", type=Path)
    args = parser.parse_args()
    try:
        cutoff, since = iso_date(args.as_of), iso_date(args.since)
        if since > cutoff:
            raise InputError("since must precede as-of")
        destination = args.destination or Path("data/sf") / cutoff.isoformat()
        fetch(destination, cutoff, since)
    except (OSError, ValueError, KeyError, TypeError) as exc:
        print(f"fetch: {exc}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
