"""Published figures: a contract, the checks PC-100 to PC-113 and a side-by-side view.

Where record-level data is not open, permit-clock records each figure a dashboard
publishes together with what the figure states about itself: the statistic, the day
basis, the start and end events, the permits it covers, what one counted item is,
the as-of date, the publisher and where it was read. The checks report what a
figure leaves unstated, where figures shown side by side are not alike, and where a
figure republished by another publisher differs from its source.
"""

from collections import defaultdict
from dataclasses import dataclass
from datetime import date
from pathlib import Path

from .check import Issue
from .contract import NUMBER, SLUG, Export, InputError, RawRow, _read_table, iso_date

METRIC_FIELDS = (
    "metric_id",
    "publisher",
    "jurisdiction",
    "area",
    "measure",
    "label",
    "kind",
    "statistic",
    "day_basis",
    "start_event",
    "end_event",
    "clock_part",
    "scope",
    "unit",
    "value",
    "as_of",
    "retrieved",
    "reported_by",
    "comparison",
    "source_url",
    "note",
)
REQUIRED = (
    "metric_id",
    "publisher",
    "jurisdiction",
    "area",
    "measure",
    "label",
    "kind",
    "value",
    "retrieved",
    "source_url",
)
SLUG_FIELDS = (
    "metric_id",
    "publisher",
    "jurisdiction",
    "area",
    "measure",
    "start_event",
    "end_event",
    "scope",
    "unit",
    "reported_by",
    "comparison",
)
KINDS = frozenset({"duration", "count"})
STATISTICS = {"duration": frozenset({"mean", "median"}), "count": frozenset({"count"})}
DAY_BASES = frozenset({"calendar", "business"})
CLOCK_PARTS = frozenset({"total", "agency_review", "with_applicant"})


@dataclass(frozen=True)
class Metric:
    line: int
    metric_id: str
    publisher: str
    jurisdiction: str
    area: str
    measure: str
    label: str
    kind: str
    statistic: str
    day_basis: str
    start_event: str
    end_event: str
    clock_part: str
    scope: str
    unit: str
    value: float
    as_of: date | None
    retrieved: date
    reported_by: str
    comparison: str
    source_url: str
    note: str

    @property
    def place(self) -> tuple[str, str, str]:
        """What the figure is about: jurisdiction, area and measure."""
        return self.jurisdiction, self.area, self.measure


@dataclass(frozen=True)
class CheckedMetrics:
    table: Export
    metrics: list[Metric]
    issues: list[Issue]

    @property
    def error_lines(self) -> set[int]:
        return {item.line for item in self.issues if item.severity == "error"}

    def codes(self, line: int) -> list[str]:
        return sorted({item.code for item in self.issues if item.line == line})


def read_metrics(path: Path) -> Export:
    try:
        with path.open(encoding="utf-8-sig", newline="") as stream:
            return _read_table(stream, path.name, METRIC_FIELDS)
    except (OSError, UnicodeError) as exc:
        raise InputError(f"{path}: {exc}") from exc


def _parse(raw: RawRow, cutoff: date) -> tuple[Metric | None, list[Issue]]:
    fields = raw.values
    if fields is None:
        return None, [Issue(raw.line, "PC-100", "columns", "Wrong number of fields")]
    invalid = [name for name in REQUIRED if not fields[name].strip()]
    invalid += [
        name
        for name in SLUG_FIELDS
        if fields[name] and name not in invalid and not SLUG.fullmatch(fields[name])
    ]
    kind = fields["kind"]
    if kind and kind not in KINDS:
        invalid.append("kind")
    if fields["statistic"] and fields["statistic"] not in STATISTICS.get(kind, frozenset()):
        invalid.append("statistic")
    duration_only = {
        "day_basis": DAY_BASES,
        "clock_part": CLOCK_PARTS,
    }
    for name, allowed in duration_only.items():
        if fields[name] and (kind != "duration" or fields[name] not in allowed):
            invalid.append(name)
    value = fields["value"]
    number = float(value) if NUMBER.fullmatch(value) else None
    if value and (number is None or number < 0):
        invalid.append("value")
    dates: dict[str, date | None] = {}
    for name in ("as_of", "retrieved"):
        try:
            dates[name] = iso_date(fields[name]) if fields[name] else None
        except ValueError:
            invalid.append(name)
            dates[name] = None
    retrieved = dates["retrieved"]
    as_of = dates["as_of"]
    if retrieved is not None and retrieved > cutoff:
        invalid.append("retrieved")
    if as_of is not None and retrieved is not None and as_of > retrieved:
        invalid.append("as_of")
    if fields["source_url"] and not fields["source_url"].startswith("https://"):
        invalid.append("source_url")
    issues = [
        Issue(raw.line, "PC-100", name, "Expected a contract value")
        for name in dict.fromkeys(invalid)
    ]
    if issues or number is None or retrieved is None:
        return None, issues
    metric = Metric(
        line=raw.line,
        metric_id=fields["metric_id"],
        publisher=fields["publisher"],
        jurisdiction=fields["jurisdiction"],
        area=fields["area"],
        measure=fields["measure"],
        label=fields["label"].strip(),
        kind=kind,
        statistic=fields["statistic"],
        day_basis=fields["day_basis"],
        start_event=fields["start_event"],
        end_event=fields["end_event"],
        clock_part=fields["clock_part"],
        scope=fields["scope"],
        unit=fields["unit"],
        value=number,
        as_of=as_of,
        retrieved=retrieved,
        reported_by=fields["reported_by"],
        comparison=fields["comparison"],
        source_url=fields["source_url"],
        note=fields["note"].strip(),
    )
    return metric, []


def _unstated(metric: Metric) -> list[Issue]:
    found: list[tuple[str, str, str]] = []
    if metric.kind == "duration":
        if not metric.day_basis:
            found.append(("PC-102", "day_basis", "Calendar or business days is not stated"))
        if not metric.statistic:
            found.append(("PC-103", "statistic", "Mean or median is not stated"))
        if not metric.start_event or not metric.end_event:
            missing = [n for n in ("start_event", "end_event") if not getattr(metric, n)]
            found.append(("PC-104", missing[0], "Not stated: " + ", ".join(missing)))
    if not metric.scope:
        found.append(("PC-105", "scope", "The permits this figure covers are not stated"))
    if metric.as_of is None:
        found.append(("PC-106", "as_of", "No as-of date accompanies the figure"))
    if metric.kind == "count" and not metric.unit:
        found.append(("PC-107", "unit", "Applications, parcels, permits or addresses?"))
    return [Issue(metric.line, code, field, detail) for code, field, detail in found]


def _stated_mix(rows: list[Metric], attribute: str) -> dict[str, list[int]]:
    seen: dict[str, list[int]] = defaultdict(list)
    for row in rows:
        value = str(getattr(row, attribute))
        if value:
            seen[value].append(row.line)
    return seen


def _describe(seen: dict[str, list[int]]) -> str:
    return "; ".join(
        f"{value} on line{'s' if len(lines) > 1 else ''} {', '.join(map(str, lines))}"
        for value, lines in sorted(seen.items())
    )


def _side_by_side(metrics: list[Metric]) -> list[Issue]:
    groups: dict[tuple[str, str], list[Metric]] = defaultdict(list)
    for metric in metrics:
        if metric.comparison:
            groups[metric.comparison, metric.measure].append(metric)
    issues: list[Issue] = []
    for rows in groups.values():
        durations = [row for row in rows if row.kind == "duration"]
        for code, attribute in (("PC-108", "statistic"), ("PC-109", "day_basis")):
            seen = _stated_mix(durations, attribute)
            if len(seen) > 1:
                issues += [
                    Issue(row.line, code, attribute, _describe(seen))
                    for row in durations
                    if str(getattr(row, attribute))
                ]
        scopes: dict[str, set[str]] = defaultdict(set)
        for row in rows:
            if row.scope:
                scopes[row.jurisdiction].add(row.scope)
        stated = {jurisdiction: frozenset(found) for jurisdiction, found in scopes.items()}
        if len(stated) > 1 and len(set(stated.values())) > 1:
            detail = "; ".join(
                f"{jurisdiction}: {', '.join(sorted(found))}"
                for jurisdiction, found in sorted(stated.items())
            )
            issues += [Issue(row.line, "PC-110", "scope", detail) for row in rows if row.scope]
    return issues


def _fmt(metric: Metric) -> str:
    basis = f" {metric.day_basis} days" if metric.day_basis else ""
    scope = f", {metric.scope}" if metric.scope else ""
    unit = f", per {metric.unit}" if metric.unit and metric.kind == "count" else ""
    stamp = metric.as_of.isoformat() if metric.as_of else "no as-of date"
    return f"{metric.value:g}{basis}{scope}{unit} ({stamp}, line {metric.line})"


def _republished(metrics: list[Metric]) -> list[Issue]:
    by_publisher: dict[tuple[str, tuple[str, str, str]], list[Metric]] = defaultdict(list)
    for metric in metrics:
        by_publisher[metric.publisher, metric.place].append(metric)
    issues: list[Issue] = []
    for metric in metrics:
        if not metric.reported_by:
            continue
        sources = by_publisher.get((metric.reported_by, metric.place), [])
        if metric.scope and sources:
            scopes = sorted({s.scope or "no stated scope" for s in sources})
            sources = [s for s in sources if s.scope == metric.scope]
            if not sources:
                issues.append(
                    Issue(
                        metric.line,
                        "PC-113",
                        "scope",
                        f"{metric.reported_by} shows {metric.measure} for {metric.jurisdiction}, "
                        f"but none for {metric.scope}; its figures cover: {', '.join(scopes)}",
                    )
                )
                continue
        if not sources:
            issues.append(
                Issue(
                    metric.line,
                    "PC-113",
                    "reported_by",
                    f"{metric.reported_by} shows no {metric.measure} for "
                    f"{metric.jurisdiction} ({metric.area})",
                )
            )
            continue
        shown = "; ".join(_fmt(s) for s in sources)
        differs = [
            name
            for name in ("day_basis", "unit")
            if getattr(metric, name)
            and all(getattr(s, name) and getattr(s, name) != getattr(metric, name) for s in sources)
        ]
        if differs:
            issues.append(
                Issue(
                    metric.line,
                    "PC-111",
                    differs[0],
                    f"Here {_fmt(metric)}; {metric.reported_by} shows {shown}",
                )
            )
        if all(s.value != metric.value or s.as_of != metric.as_of for s in sources):
            issues.append(
                Issue(
                    metric.line,
                    "PC-112",
                    "value",
                    f"Here {_fmt(metric)}; {metric.reported_by} shows {shown}",
                )
            )
    return issues


def check_metrics(table: Export) -> CheckedMetrics:
    metrics: list[Metric] = []
    issues: list[Issue] = []
    seen: dict[str, list[int]] = defaultdict(list)
    for raw in table.rows:
        metric, found = _parse(raw, table.as_of)
        issues += found
        if raw.values is not None and raw.values["metric_id"]:
            seen[raw.values["metric_id"]].append(raw.line)
        if metric is not None:
            metrics.append(metric)
    duplicates = {line for lines in seen.values() if len(lines) > 1 for line in lines}
    issues += [
        Issue(line, "PC-101", "metric_id", "Every occurrence is excluded")
        for line in sorted(duplicates)
    ]
    metrics = [metric for metric in metrics if metric.line not in duplicates]
    for metric in metrics:
        issues += _unstated(metric)
    issues += _side_by_side(metrics)
    issues += _republished(metrics)
    issues.sort(key=lambda item: (item.line, item.code, item.field))
    return CheckedMetrics(table, metrics, issues)
