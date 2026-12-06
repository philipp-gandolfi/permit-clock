"""The portable observation contract and strict CSV input."""

import csv
import re
from dataclasses import dataclass
from datetime import date
from pathlib import Path
from typing import TextIO

DATE_FIELDS = (
    "event_start_date",
    "event_end_date",
    "submitted_date",
    "complete_date",
    "first_comment_date",
    "resubmitted_date",
    "fee_due_date",
    "paid_date",
    "issued_date",
)
FIELDS = (
    "record_id",
    "jurisdiction",
    "source_id",
    "observation",
    "permit_type",
    "permit_family",
    "route",
    "event_basis",
    "payment_required",
    "source_excluded",
    *DATE_FIELDS,
    "source_business_days",
)
OBSERVATIONS = frozenset(
    {
        "permit",
        "preapplication",
        "filing_to_issuance",
        "completeness_review",
        "first_review",
        "revision_review",
        "approval_review",
        "other_review",
    }
)
SLUG = re.compile(r"[a-z0-9][a-z0-9._-]{0,79}")
DATE = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}")
NUMBER = re.compile(r"-?[0-9]{1,9}(?:\.[0-9]{1,6})?")
REQUIRED_TOKENS = FIELDS[:6]
OPTIONAL_ENUMS = {
    "route": frozenset({"otc", "in-house"}),
    "payment_required": frozenset({"yes", "no"}),
    "source_excluded": frozenset({"yes"}),
}


class InputError(ValueError):
    """A file could not be interpreted as a permit-clock export."""


@dataclass(frozen=True)
class RawRow:
    line: int
    values: dict[str, str] | None


@dataclass(frozen=True)
class Export:
    name: str
    as_of: date
    synthetic: bool
    rows: list[RawRow]


@dataclass(frozen=True)
class Observation:
    line: int
    record_id: str
    jurisdiction: str
    source_id: str
    observation: str
    permit_type: str
    permit_family: str
    route: str
    event_basis: str
    payment_required: str
    source_excluded: bool
    dates: dict[str, date | None]
    source_business_days: float | None

    @property
    def key(self) -> tuple[str, str, str]:
        return self.jurisdiction, self.source_id, self.record_id


def iso_date(value: str) -> date:
    if not DATE.fullmatch(value):
        raise ValueError("expected YYYY-MM-DD")
    return date.fromisoformat(value)


def _read_csv(stream: TextIO, name: str) -> Export:
    return _read_table(stream, name, FIELDS)


def _read_table(stream: TextIO, name: str, fields: tuple[str, ...]) -> Export:
    """Read a preamble with '# as_of:', a header with each field once, and raw rows."""
    as_of = None
    synthetic = False
    preamble_lines = 0
    while True:
        first_line = stream.readline()
        if not first_line.startswith("#"):
            break
        preamble_lines += 1
        comment = first_line[1:].strip()
        if comment.startswith("as_of:"):
            if as_of is not None:
                raise InputError(f"{name}:{preamble_lines}: repeated as_of")
            try:
                as_of = iso_date(comment.partition(":")[2].strip())
            except ValueError as exc:
                raise InputError(f"{name}:{preamble_lines}: invalid as_of date") from exc
        synthetic |= comment == "SYNTHETIC"

    if as_of is None:
        raise InputError(f"{name}: add a '# as_of: YYYY-MM-DD' line before the header")

    # Seek back to the header without buffering the rest of the file.
    stream.seek(0)
    for _ in range(preamble_lines):
        stream.readline()
    reader = csv.reader(stream, strict=True)
    line = preamble_lines + 1
    rows = []
    try:
        header = next(reader, [])
        if len(header) != len(fields) or set(header) != set(fields):
            raise InputError(f"{name}:{line}: header must contain each contract field once")
        while True:
            line = preamble_lines + reader.line_num + 1
            cells = next(reader, None)
            if cells is None:
                break
            rows.append(
                RawRow(
                    line,
                    dict(zip(header, cells, strict=True)) if len(cells) == len(header) else None,
                )
            )
    except csv.Error as exc:
        raise InputError(f"{name}:{line}: malformed CSV ({exc})") from exc
    return Export(name, as_of, synthetic, rows)


def read_export(path: Path) -> Export:
    try:
        with path.open(encoding="utf-8-sig", newline="") as stream:
            return _read_csv(stream, path.name)
    except (OSError, UnicodeError) as exc:
        raise InputError(f"{path}: {exc}") from exc
