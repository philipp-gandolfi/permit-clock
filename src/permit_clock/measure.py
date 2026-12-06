"""Elapsed-day measures, explicit cohorts, and denominator accounting."""

import math
from collections import defaultdict
from collections.abc import Iterable
from dataclasses import dataclass
from datetime import date, timedelta
from statistics import median
from typing import Literal

from .check import Checked
from .contract import Observation

DayBasis = Literal["calendar", "source-business", "weekdays"]
STRETCHES = {
    "intake": ("submitted_date", "complete_date"),
    "city_review": ("complete_date", "first_comment_date"),
    "applicant_turn": ("first_comment_date", "resubmitted_date"),
    "payment": ("fee_due_date", "paid_date"),
    "issuance": ("paid_date", "issued_date"),
    "total": ("submitted_date", "issued_date"),
    "city_only": ("submitted_date", "issued_date"),
}
EVENT_NAMES = {
    "filing_to_issuance": "filing_to_issuance",
    "completeness_review": "completeness_letter",
    "first_review": "first_comments",
    "revision_review": "revision_response",
    "approval_review": "planning_approval",
    "other_review": "other_review",
}
TARGETS = {"completeness_letter": 21, "first_comments": 30, "revision_response": 14}


def elapsed(start: date, end: date, basis: DayBasis, holidays: frozenset[date]) -> int:
    if basis == "calendar":
        return (end - start).days
    return sum(
        (start + timedelta(days=day)).weekday() < 5 and start + timedelta(days=day) not in holidays
        for day in range(1, (end - start).days + 1)
    )


def percentile(values: list[float], fraction: float) -> float:
    ordered = sorted(values)
    position = (len(ordered) - 1) * fraction
    lo, hi = math.floor(position), math.ceil(position)
    return ordered[lo] + (ordered[hi] - ordered[lo]) * (position - lo)


def _interval(row: Observation, stretch: str) -> tuple[date | None, date | None]:
    start, end = STRETCHES.get(stretch, ("event_start_date", "event_end_date"))
    return row.dates[start], row.dates[end]


def _city_only(row: Observation, basis: DayBasis, holidays: frozenset[date]) -> float | None:
    start, end = _interval(row, "total")
    spans = [_interval(row, name) for name in ("applicant_turn", "payment")]
    if start is None or end is None or any(a is None or b is None for a, b in spans):
        return None
    present = sorted((a, b) for a, b in spans if a is not None and b is not None)
    if any(a < start or b > end or b < a for a, b in present):
        return None
    merged: list[tuple[date, date]] = []
    for a, b in present:
        if merged and a <= merged[-1][1]:
            merged[-1] = merged[-1][0], max(merged[-1][1], b)
        else:
            merged.append((a, b))
    return elapsed(start, end, basis, holidays) - sum(
        elapsed(a, b, basis, holidays) for a, b in merged
    )


def duration(
    row: Observation, stretch: str, basis: DayBasis, holidays: frozenset[date] = frozenset()
) -> float | None:
    start, end = _interval(row, stretch)
    if start is None or end is None or end < start:
        return None
    if basis == "source-business":
        return row.source_business_days if stretch in {"total", "filing_to_issuance"} else None
    if stretch == "city_only":
        return _city_only(row, basis, holidays)
    return elapsed(start, end, basis, holidays)


def without_payment(
    row: Observation, stretch: str, basis: DayBasis, holidays: frozenset[date]
) -> float | None:
    if stretch not in {"total", "filing_to_issuance"} or basis == "source-business":
        return None
    start, end = _interval(row, stretch)
    a, b = _interval(row, "payment")
    if start is None or end is None or a is None or b is None:
        return None
    if not start <= a <= b <= end:
        return None
    total, payment = (
        duration(row, stretch, basis, holidays),
        duration(row, "payment", basis, holidays),
    )
    return None if total is None or payment is None else total - payment


@dataclass(frozen=True)
class Summary:
    source: str
    observation: str
    permit_type: str
    family: str
    route: str
    month: str
    stretch: str
    basis: str
    variant: str
    endpoints: str
    total: int
    n: int
    errors: int
    source_excluded: int
    missing: int
    median: float | None
    p75: float | None
    p90: float | None
    threshold: int | None
    share: float | None
    lines: tuple[int, ...]


def anchor(row: Observation) -> date | None:
    if row.observation in {"permit", "preapplication"}:
        return row.dates["issued_date"]
    if row.observation in {"filing_to_issuance", "approval_review"}:
        return row.dates["event_end_date"]
    return row.dates["event_start_date"]


def measures(row: Observation) -> Iterable[str]:
    return (
        STRETCHES
        if row.observation == "permit"
        else (EVENT_NAMES.get(row.observation, "other_review"),)
    )


def summarize(
    checked: Checked, basis: DayBasis = "calendar", holidays: frozenset[date] = frozenset()
) -> list[Summary]:
    groups: dict[tuple[str, str, str, str, str, str], list[Observation]] = defaultdict(list)
    for row in checked.rows:
        event = anchor(row)
        month = event.strftime("%Y-%m") if event else "unassigned"
        groups[
            (row.source_id, row.observation, row.permit_type, row.permit_family, row.route, month)
        ].append(row)
    bad = checked.error_lines
    summaries = []
    for key, rows in sorted(groups.items()):
        for stretch in measures(rows[0]):
            variants = (
                ("inclusive", "payment-removed")
                if stretch in {"total", "filing_to_issuance"}
                else ("inclusive",)
            )
            for variant in variants:
                valid: list[tuple[int, float]] = []
                errors, excluded, missing = 0, 0, 0
                for row in rows:
                    if row.line in bad:
                        errors += 1
                    elif row.source_excluded:
                        excluded += 1
                    else:
                        value = (
                            without_payment(row, stretch, basis, holidays)
                            if variant == "payment-removed"
                            else duration(row, stretch, basis, holidays)
                        )
                        if value is None:
                            missing += 1
                        else:
                            valid.append((row.line, value))
                values = [value for _, value in valid]
                threshold = TARGETS.get(stretch) if basis == "calendar" else None
                if stretch == "total" and basis == "source-business":
                    threshold = 2
                if stretch == "filing_to_issuance" and key[4] == "otc" and basis == "calendar":
                    threshold = 1
                start_name, end_name = STRETCHES.get(
                    stretch, ("event_start_date", "event_end_date")
                )
                summaries.append(
                    Summary(
                        *key,
                        stretch,
                        basis,
                        variant,
                        f"{start_name} -> {end_name}",
                        len(rows),
                        len(values),
                        errors,
                        excluded,
                        missing,
                        median(values) if values else None,
                        percentile(values, 0.75) if values else None,
                        percentile(values, 0.90) if values else None,
                        threshold,
                        sum(v <= threshold for v in values) / len(values) * 100
                        if threshold is not None and values
                        else None,
                        tuple(line for line, _ in valid),
                    )
                )
    return summaries
