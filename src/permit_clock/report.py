"""Markdown rendering with coverage on every metric row."""

from .check import RULES, Checked
from .measure import Summary
from .metrics import CheckedMetrics

# Rules whose detail text explains the finding better than the title.
DETAILED = frozenset(
    {"PC-100", "PC-101", "PC-108", "PC-109", "PC-110", "PC-111", "PC-112", "PC-113"}
)


def number(value: float | None) -> str:
    return "" if value is None else f"{value:,.2f}".rstrip("0").rstrip(".")


LINE_LIMIT = 20
"""Lines listed per finding in a check report unless every line is asked for."""


def _cell(text: str) -> str:
    return text.replace("|", "/")


def check_report(checked: Checked, all_lines: bool = False) -> str:
    """Render the check results.

    The summary counts each rule and field once, with the first and last line and
    one example. The line table lists every distinct finding; a finding repeated
    with the same detail appears at most LINE_LIMIT times unless all_lines is set,
    so that a finding on every row does not bury the others.
    """
    by_rule: dict[tuple[str, str], list[int]] = {}
    example: dict[tuple[str, str], str] = {}
    for item in checked.issues:
        by_rule.setdefault((item.code, item.field), []).append(item.line)
        example.setdefault((item.code, item.field), item.detail)
    lines = [
        "# Permit date checks",
        "",
        f"File `{checked.export.name}`, cutoff {checked.export.as_of}.",
        f"Input records {len(checked.export.rows):,}, error rows {len(checked.error_lines):,}.",
        "",
    ]
    if checked.export.synthetic:
        lines.insert(2, "SYNTHETIC")
    if not by_rule:
        lines.append("No findings.")
    else:
        lines.extend(
            [
                "## Findings by rule",
                "",
                "| Rule | Severity | Field | Lines | First line | Last line | Example |",
                "|---|---|---|---:|---:|---:|---|",
            ]
        )
        for (code, field), found in sorted(by_rule.items()):
            lines.append(
                f"| `{code}` | {RULES[code].severity} | `{field}` | {len(found):,} | "
                f"{min(found)} | {max(found)} | {_cell(example[(code, field)])} |"
            )
        lines.extend(
            [
                "",
                "## Findings by line",
                "",
                "| Physical line | Rule | Severity | Field | Detail |",
                "|---|---|---|---|---|",
            ]
        )
        listed: dict[tuple[str, str, str], int] = {}
        hidden = 0
        for item in checked.issues:
            key = (item.code, item.field, item.detail)
            listed[key] = listed.get(key, 0) + 1
            if not all_lines and listed[key] > LINE_LIMIT:
                hidden += 1
                continue
            lines.append(
                f"| {item.line} | `{item.code}` | {item.severity} | `{item.field}` | "
                f"{_cell(item.detail)} |"
            )
        if hidden:
            lines.extend(
                [
                    "",
                    f"Not listed: {hidden:,} further lines whose finding repeats one shown "
                    f"above word for word; each appears at most {LINE_LIMIT} times. "
                    "`permit-clock check FILE --all-lines` lists every line.",
                ]
            )
    lines.extend(
        [
            "",
            "All duplicate occurrences and error rows are excluded from measures.",
            "Source-flagged observations are counted separately and excluded.",
            "",
        ]
    )
    return "\n".join(lines)


def measure_report(checked: Checked, summaries: list[Summary]) -> str:
    lines = [
        "# Permit stretches by month",
        "",
        f"File `{checked.export.name}`, extraction cutoff {checked.export.as_of}.",
        "",
        "Calendar days use end date minus start date. Source-business days are the publisher's "
        "duration field. Weekdays use (start, end] and supplied holidays. "
        "Unknown payment intervals remain blank.",
        "Cohort month uses issuance for permits and filing-to-issuance, approval for Planning "
        "approval, and review start for review events. Unassigned includes open permits and "
        "missing anchors. Each source retains its own observation grain.",
        "Percentiles use linear interpolation at (n - 1) × p. Shares use measured rows only. "
        "The OTC one-day goal applies to the median, and its share is contextual. Review "
        "share goals are 75%. The portal two-business-day goal applies to the median. "
        "A share within two days is contextual.",
        "Excluded columns account for errors, source flags and missing required endpoints. "
        "Open reviews are excluded from duration shares and counted under missing. "
        "Threshold shares consequently differ from dashboards that include overdue open reviews.",
        "Payment-removed requires fee due and paid dates contained in the measured interval. "
        "city_only additionally requires applicant response and resubmission dates, subtracting "
        "the union of both applicant intervals. These public datasets supply no payment pair.",
        "",
        "| Source | Observation | Type | Family | Route | Month | Stretch | Endpoints | Days | "
        "Variant | Total | n | Error rows | Source flags | Missing | Median | p75 | p90 | "
        "Threshold | Within threshold % |",
        "|---|---|---|---|---|---|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|",
    ]
    if checked.export.synthetic:
        lines.insert(2, "SYNTHETIC")
    for s in summaries:
        cells = [
            s.source,
            s.observation,
            s.permit_type,
            s.family,
            s.route,
            s.month,
            s.stretch,
            s.endpoints,
            s.basis,
            s.variant,
            str(s.total),
            str(s.n),
            str(s.errors),
            str(s.source_excluded),
            str(s.missing),
            number(s.median),
            number(s.p75),
            number(s.p90),
            str(s.threshold) if s.threshold is not None else "",
            number(s.share),
        ]
        lines.append("| " + " | ".join(cells) + " |")
    lines.extend(
        [
            "",
            f"Physical lines absent after structural parsing "
            f"{len(checked.export.rows) - len(checked.rows)}.",
            "This report measures recorded intervals. Interpretation requires the "
            "source definitions and the metric definitions document.",
            "",
        ]
    )
    return "\n".join(lines)


def contract_report() -> str:
    return "\n".join(f"{code} {rule.severity} {rule.title}" for code, rule in RULES.items()) + "\n"


def _whole(value: float) -> str:
    return f"{value:,.0f}" if value == int(value) else f"{value:,.2f}"


def _heading(measure: str) -> str:
    return measure.replace("_", " ").capitalize()


def metrics_report(checked: CheckedMetrics) -> str:
    """Published figures side by side, one table per measure, with their findings."""
    table = checked.table
    lines = [
        "# Published figures side by side",
        "",
        f"File `{table.name}`, compiled {table.as_of}. "
        f"Figures {len(table.rows):,}, error rows {len(checked.error_lines):,}.",
        "",
        "Each row repeats a figure as a dashboard or release publishes it, with what the "
        "figure states about itself. A blank cell means the source does not say. The last "
        "column lists the rules that apply to the row; the tables at the end explain them.",
        "",
    ]
    if table.synthetic:
        lines.insert(2, "SYNTHETIC")
    order: dict[str, int] = {}
    for metric in checked.metrics:
        order.setdefault(metric.measure, len(order) + (0 if metric.kind == "duration" else 1000))
    for measure in sorted(order, key=order.__getitem__):
        rows = [m for m in checked.metrics if m.measure == measure]
        durations = rows[0].kind == "duration"
        lines += [f"## {_heading(measure)}", ""]
        if durations:
            lines += [
                "| Publisher | Jurisdiction | Area | Label as published | Value | Statistic | "
                "Days | From | To | Covers | As of | Line | Rules |",
                "|---|---|---|---|---:|---|---|---|---|---|---|---:|---|",
            ]
        else:
            lines += [
                "| Publisher | Jurisdiction | Area | Label as published | Value | One item is | "
                "Covers | As of | Line | Rules |",
                "|---|---|---|---|---:|---|---|---|---:|---|",
            ]
        for m in rows:
            stamp = m.as_of.isoformat() if m.as_of else ""
            rules = ", ".join(checked.codes(m.line))
            head = [m.publisher, m.jurisdiction, m.area, _cell(m.label), _whole(m.value)]
            if durations:
                cells = head + [
                    m.statistic,
                    m.day_basis,
                    m.start_event,
                    m.end_event,
                    m.scope,
                    stamp,
                    str(m.line),
                    rules,
                ]
            else:
                cells = head + [m.unit, m.scope, stamp, str(m.line), rules]
            lines.append("| " + " | ".join(cells) + " |")
        lines.append("")
    by_rule: dict[str, list[int]] = {}
    for item in checked.issues:
        by_rule.setdefault(item.code, []).append(item.line)
    lines += ["## Rules that apply", ""]
    if not by_rule:
        lines += ["No findings.", ""]
    else:
        lines += ["| Rule | Severity | Rows | Title |", "|---|---|---:|---|"]
        for code in sorted(by_rule):
            rule, rows_hit = RULES[code], len(set(by_rule[code]))
            lines.append(f"| `{code}` | {rule.severity} | {rows_hit} | {rule.title} |")
        lines.append("")
    detailed = [i for i in checked.issues if i.code in DETAILED]
    if detailed:
        lines += [
            "## Details",
            "",
            "| Line | Rule | Field | Detail |",
            "|---:|---|---|---|",
        ]
        lines += [f"| {i.line} | `{i.code}` | `{i.field}` | {_cell(i.detail)} |" for i in detailed]
        lines.append("")
    lines += [
        "A republished figure can differ from its source because the two were read on "
        "different days or define the figure differently. The rules name the difference; "
        "they do not say which figure is right.",
        "",
    ]
    return "\n".join(lines)
