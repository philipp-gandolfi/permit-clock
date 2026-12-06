"""Row-level checks shared by every jurisdiction."""

from collections import Counter
from collections.abc import Iterable
from dataclasses import dataclass
from datetime import date
from typing import Literal

from .contract import (
    DATE_FIELDS,
    NUMBER,
    OBSERVATIONS,
    OPTIONAL_ENUMS,
    REQUIRED_TOKENS,
    SLUG,
    Export,
    Observation,
    RawRow,
    iso_date,
)

Severity = Literal["error", "warning", "info"]


@dataclass(frozen=True)
class Rule:
    severity: Severity
    title: str


RULES = {
    "PC-001": Rule("error", "A required value is missing or a value cannot be read"),
    "PC-002": Rule("error", "Dates run backward"),
    "PC-003": Rule("error", "A record key appears more than once"),
    "PC-004": Rule("error", "An event date is after the extraction cutoff"),
    "PC-005": Rule("error", "Payment precedes the fee due event"),
    "PC-006": Rule("warning", "The input lacks a separate payment date for an issued observation"),
    "PC-007": Rule("info", "Permit type is unknown"),
    "PC-008": Rule("warning", "The source flags this observation for exclusion"),
    "PC-009": Rule("error", "A published business-day duration is negative"),
    # Published figures (metrics.py): what a dashboard number states about itself.
    "PC-100": Rule("error", "A figure is missing a required value or a value cannot be read"),
    "PC-101": Rule("error", "A figure ID appears more than once"),
    "PC-102": Rule("warning", "A duration does not state its day basis"),
    "PC-103": Rule("warning", "A duration does not state whether it is a mean or a median"),
    "PC-104": Rule("warning", "A duration does not state its start and end events"),
    "PC-105": Rule("warning", "A figure does not state which permits it covers"),
    "PC-106": Rule("warning", "A figure does not state its as-of date"),
    "PC-107": Rule("info", "A count does not state what one counted item is"),
    "PC-108": Rule("warning", "Figures shown side by side mix means and medians"),
    "PC-109": Rule("warning", "Figures shown side by side mix calendar and business days"),
    "PC-110": Rule("warning", "Figures shown side by side cover different permits"),
    "PC-111": Rule(
        "warning", "A republished figure uses a different day basis or unit than its source"
    ),
    "PC-112": Rule("info", "A republished figure differs in value or date from its source"),
    "PC-113": Rule("info", "A republished figure does not appear on the source it names"),
}


@dataclass(frozen=True)
class Issue:
    line: int
    code: str
    field: str
    detail: str

    @property
    def severity(self) -> Severity:
        return RULES[self.code].severity


@dataclass(frozen=True)
class Checked:
    export: Export
    rows: list[Observation]
    issues: list[Issue]

    @property
    def error_lines(self) -> set[int]:
        return {item.line for item in self.issues if item.severity == "error"}


SEQUENCES = (
    ("event_start_date", "event_end_date"),
    ("submitted_date", "complete_date", "first_comment_date", "resubmitted_date", "issued_date"),
    ("submitted_date", "fee_due_date", "issued_date"),
    ("submitted_date", "paid_date", "issued_date"),
)


def _parse(raw: RawRow) -> tuple[Observation | None, list[Issue]]:
    fields = raw.values
    if fields is None:
        return None, [Issue(raw.line, "PC-001", "columns", "Wrong number of fields")]

    invalid = [name for name in REQUIRED_TOKENS if not SLUG.fullmatch(fields[name])]
    if fields["observation"] not in OBSERVATIONS and "observation" not in invalid:
        invalid.append("observation")
    invalid.extend(
        name
        for name, values in OPTIONAL_ENUMS.items()
        if fields[name] and fields[name] not in values
    )
    if fields["event_basis"] and not SLUG.fullmatch(fields["event_basis"]):
        invalid.append("event_basis")

    dates: dict[str, date | None] = {}
    for name in DATE_FIELDS:
        try:
            dates[name] = iso_date(fields[name]) if fields[name] else None
        except ValueError:
            invalid.append(name)
            dates[name] = None
    start_required = (
        "submitted_date"
        if fields["observation"] in {"permit", "preapplication"}
        else "event_start_date"
    )
    if not fields[start_required]:
        invalid.append(start_required)
    if fields["observation"] == "filing_to_issuance" and not fields["event_end_date"]:
        invalid.append("event_end_date")

    business = fields["source_business_days"]
    count = float(business) if NUMBER.fullmatch(business) else None
    if business and count is None:
        invalid.append("source_business_days")

    issues = [Issue(raw.line, "PC-001", name, "Expected a contract value") for name in invalid]
    # Keep parseable metadata even for erroneous rows so reports can account for exclusions.
    return Observation(
        raw.line,
        fields["record_id"],
        fields["jurisdiction"],
        fields["source_id"],
        fields["observation"],
        fields["permit_type"],
        fields["permit_family"],
        fields["route"],
        fields["event_basis"],
        fields["payment_required"],
        fields["source_excluded"] == "yes",
        dates,
        count,
    ), issues


def _row_checks(row: Observation, as_of: date) -> Iterable[Issue]:
    dates = row.dates
    violations: set[tuple[str, str]] = set()
    for sequence in SEQUENCES:
        present = [(field, dates[field]) for field in sequence if dates[field] is not None]
        for (start_name, start), (end_name, end) in zip(present, present[1:], strict=False):
            if start is not None and end is not None and end < start:
                violations.add((start_name, end_name))
    for start_name, end_name in sorted(violations):
        yield Issue(
            row.line,
            "PC-002",
            end_name,
            f"{dates[end_name]} precedes {start_name} ({dates[start_name]})",
        )
    for field, value in dates.items():
        if value is not None and value > as_of:
            yield Issue(row.line, "PC-004", field, f"{value} is after {as_of}")

    paid, due = dates["paid_date"], dates["fee_due_date"]
    if paid is not None and due is not None and paid < due:
        yield Issue(row.line, "PC-005", "paid_date", f"{paid} precedes {due}")
    if (
        row.payment_required == "yes"
        and not paid
        and (
            dates["issued_date"]
            or row.observation == "filing_to_issuance"
            and dates["event_end_date"]
        )
    ):
        yield Issue(
            row.line,
            "PC-006",
            "paid_date",
            "No separate payment date in the input; not evidence of nonpayment",
        )
    if row.permit_type == "unknown":
        yield Issue(row.line, "PC-007", "permit_type", "No documented permit type is available")
    if row.source_excluded:
        yield Issue(row.line, "PC-008", "source_excluded", "Excluded from duration statistics")
    if row.source_business_days is not None and row.source_business_days < 0:
        yield Issue(row.line, "PC-009", "source_business_days", "Expected zero or more days")


def check(export: Export) -> Checked:
    rows, issues = [], []
    for raw in export.rows:
        row, parse_issues = _parse(raw)
        issues.extend(parse_issues)
        if row is not None:
            rows.append(row)
            issues.extend(_row_checks(row, export.as_of))
    counts = Counter(row.key for row in rows if row.record_id)
    issues.extend(
        Issue(row.line, "PC-003", "record_id", "Each occurrence of the key is excluded")
        for row in rows
        if counts[row.key] > 1
    )
    ordered_issues = sorted(issues, key=lambda item: (item.line, item.code, item.field))
    return Checked(export, rows, ordered_issues)
