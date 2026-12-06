"""Rebuild dated Markdown reports and static monthly tables from local CSVs."""

import argparse
import csv
import html
import json
import sys
from collections import Counter
from dataclasses import replace
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from permit_clock.check import Checked, check  # noqa: E402
from permit_clock.contract import InputError, read_export  # noqa: E402
from permit_clock.measure import Summary, summarize  # noqa: E402
from permit_clock.metrics import check_metrics, read_metrics  # noqa: E402
from permit_clock.report import (  # noqa: E402
    check_report,
    measure_report,
    metrics_report,
    number,
)


def pooled(checked: Checked) -> Checked:
    return replace(
        checked,
        rows=[
            replace(row, permit_type="all-types", permit_family="all-families")
            for row in checked.rows
        ],
    )


def page(metrics: list[Summary], snapshot: str) -> str:
    rows = []
    for s in metrics:
        if s.month == "unassigned" or s.n == 0 or s.variant != "inclusive":
            continue
        cells = [
            s.month,
            s.source,
            s.stretch,
            s.route,
            s.basis,
            str(s.n),
            number(s.median),
            number(s.p75),
            number(s.p90),
            number(s.share),
            s.endpoints,
            str(s.errors),
            str(s.source_excluded),
            str(s.missing),
        ]
        rows.append("<tr>" + "".join("<td>" + html.escape(c) + "</td>" for c in cells) + "</tr>")
    return (
        """<!doctype html>
<html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width">
<title>permit-clock · San Francisco</title>
<style>
body{font:17px/1.55 system-ui,sans-serif;color:#182c34;background:#f7f6f1;margin:2rem auto;
max-width:1450px;padding:0 1rem}h1{font:2.8rem Georgia,serif;margin-bottom:.3rem}
a{color:#18586b}table{border-collapse:collapse;width:100%;font-size:.85rem}
td,th{text-align:left;padding:.5rem;border-bottom:1px solid #c5d0d2}
th{background:#dce8e9;position:sticky;top:0} .scroll{overflow:auto}
input{font:inherit;padding:.4rem} footer{margin-top:2rem;font-size:.85rem}
</style>
<h1>Every permit has a clock.</h1>
<p>San Francisco · Snapshot """
        + html.escape(snapshot)
        + """</p>
<p>Monthly elapsed time with endpoints, day basis and excluded observations.
All permit types are pooled within each source, route and observation.</p>
<p><a href="metric-definitions.md">Metric definitions</a> ·
<a href="source-review.md">Source review</a> ·
<a href="source-spot-check.md">Source spot checks</a></p>
<p>Review cohorts use start month. Issuance cohorts use end month. December is partial.
Source-business days retain the publisher's calculation. Shares cover completed,
eligible observations. Review thresholds are 21, 30 and 14 calendar days.
The portal target is a median of two business days. OTC targets a median of one calendar day.</p>
<p>Payment-removed, applicant-turn, payment and city-only measures remain open where dates
are absent. See the detailed reports for all empty cells and exclusion counts.</p>
<label>Filter months, source or stretch <input id="filter" type="search"></label>
<div class="scroll"><table><thead><tr>"""
        + "".join(
            f"<th>{x}</th>"
            for x in [
                "Month",
                "Source",
                "Stretch",
                "Route",
                "Days",
                "n",
                "Median",
                "p75",
                "p90",
                "Within threshold %",
                "Endpoints",
                "Error rows",
                "Source flags",
                "Missing",
            ]
        )
        + """</tr></thead><tbody>"""
        + "\n".join(rows)
        + """</tbody></table></div>
<footer>Independent open-source project. Not affiliated with or endorsed by the City and
County of San Francisco or any of its departments, including PermitSF, the Planning
Department, the Department of Building Inspection and DataSF, or by OpenGov.
Code Apache 2.0. Source data PDDL. No tracking or cookies.</footer>
<script>
document.getElementById('filter').addEventListener('input', function () {
  const query = this.value.toLowerCase();
  document.querySelectorAll('tbody tr').forEach(function (row) {
    row.hidden = !row.textContent.toLowerCase().includes(query);
  });
});
</script></html>
"""
    )


def build(root: Path, snapshot: Path) -> dict[Path, str]:
    outputs: dict[Path, str] = {}
    aggregate: list[Summary] = []
    quality = [
        "# Snapshot coverage",
        "",
        f"Snapshot {snapshot.name}.",
        "",
        "| Dataset | Input rows | Error rows | Source-excluded rows | Warnings |",
        "|---|---:|---:|---:|---:|",
    ]
    for file in sorted(snapshot.glob("*-normalized.csv")):
        checked = check(read_export(file))
        source = file.name.removesuffix("-normalized.csv")
        outputs[root / "reports" / f"{source}-check.md"] = check_report(checked)
        metrics = summarize(checked)
        if source in {"tyz3-vt28", "gzxm-jz5j"}:
            metrics += summarize(checked, "source-business")
        outputs[root / "reports" / f"{source}-monthly.md"] = measure_report(checked, metrics)
        aggregate.extend(summarize(pooled(checked)))
        if source in {"tyz3-vt28", "gzxm-jz5j"}:
            aggregate.extend(summarize(pooled(checked), "source-business"))
        counts = Counter(i.severity for i in checked.issues)
        quality.append(
            f"| {source} | {len(checked.export.rows)} | {len(checked.error_lines)} | "
            f"{sum(r.source_excluded for r in checked.rows)} | {counts['warning']} |"
        )
    if not aggregate:
        raise InputError("No normalized CSVs found")
    quality += [
        "",
        "Detailed check files retain physical line numbers. Error rows and source "
        "flags are excluded. Missing endpoints are counted for each stretch. "
        "Raw allowlisted exports and column definitions are in the dated snapshot.",
        "",
    ]
    outputs[root / "reports" / "coverage.md"] = "\n".join(quality)
    outputs[root / "docs" / "index.html"] = page(aggregate, snapshot.name)
    outputs[root / "reports" / "dashboard-comparison.md"] = comparison(root, aggregate)
    # A machine-readable aggregate lets independent readers reproduce the page.
    import io

    stream = io.StringIO(newline="")
    writer = csv.writer(stream, lineterminator="\n")
    writer.writerow(
        [
            "source",
            "observation",
            "route",
            "month",
            "stretch",
            "basis",
            "variant",
            "endpoints",
            "total",
            "n",
            "errors",
            "source_flags",
            "missing",
            "median",
            "p75",
            "p90",
            "threshold",
            "within_threshold_percent",
        ]
    )
    for s in aggregate:
        writer.writerow(
            [
                s.source,
                s.observation,
                s.route,
                s.month,
                s.stretch,
                s.basis,
                s.variant,
                s.endpoints,
                s.total,
                s.n,
                s.errors,
                s.source_excluded,
                s.missing,
                number(s.median),
                number(s.p75),
                number(s.p90),
                s.threshold if s.threshold is not None else "",
                number(s.share),
            ]
        )
    outputs[root / "reports" / "monthly-summary.csv"] = stream.getvalue()
    manifest = json.loads((snapshot / "manifest.json").read_text())
    quality[2] += f" Source datasets {len(manifest['datasets'])}."
    outputs[root / "reports" / "coverage.md"] = "\n".join(quality)
    outputs.update(la_rebuild(root))
    return outputs


def la_rebuild(root: Path) -> dict[Path, str]:
    """Side-by-side reports of the published figures for the 2025 Los Angeles fires."""
    outputs: dict[Path, str] = {}
    for table in sorted((root / "data/la-rebuild").glob("published-metrics-*.csv")):
        name = table.stem.replace("published-metrics", "la-rebuild-published-figures")
        checked = check_metrics(read_metrics(table))
        outputs[root / "reports" / f"{name}.md"] = metrics_report(checked)
    return outputs


def comparison(root: Path, metrics: list[Summary]) -> str:
    lines = [
        "# March 2026 dashboard comparison",
        "",
        "Official reference is the March 1–31 dashboard screenshot in the April 15, 2026 "
        "commission presentation, pages 4–5, labeled data through April 9. "
        "The local extract was retrieved Dec. 6, 2026. Calendar intervals subtract "
        "civil dates at the endpoints named in every row.",
        "The live dashboard required JavaScript verification during review. "
        "This archived official reference supplies a same-month comparison.",
        "",
        "| Source / route | Stretch | Endpoints | Days | Official median | Local median | "
        "Official within target % | Local within target % | Official n | Local n | "
        "Error rows | Source flags | Missing |",
        "|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|",
    ]
    with (root / "data/dashboard-reference.csv").open(newline="", encoding="utf-8") as stream:
        for ref in csv.DictReader(stream):
            match = next(
                (
                    s
                    for s in metrics
                    if s.source == ref["source"]
                    and s.route == ref["route"]
                    and s.stretch == ref["stretch"]
                    and s.month == ref["month"]
                    and s.basis == "calendar"
                    and s.variant == "inclusive"
                ),
                None,
            )
            if match is None:
                continue
            s = match
            cells = [
                s.source + " / " + s.route,
                s.stretch,
                s.endpoints,
                s.basis,
                ref["official_median"],
                number(s.median),
                ref["official_share"],
                number(s.share) if ref["official_share"] else "",
                ref["official_n"],
                str(s.n),
                str(s.errors),
                str(s.source_excluded),
                str(s.missing),
            ]
            lines.append("| " + " | ".join(cells) + " |")
    lines += [
        "",
        "The edition dates differ. Local calendar measures subtract civil dates, while "
        "published source measures can use another inclusive or time-of-day convention. "
        "Local duration shares exclude open reviews, error rows and source-flagged events. "
        "Source SLA flags can include overdue open reviews. Review station filters, source "
        "corrections and dashboard transformations also require alignment. The observed "
        "differences remain unreconciled pending the team's query and calendar definitions.",
        "The OTC row has the same count in both editions, while its median differs. "
        "A matching count alone does not establish identical records or arithmetic.",
        "Payment-removed comparisons remain blank because fee due and paid dates are absent. "
        "The historical portal figures reported as of April 9 cannot be reconstructed "
        "exactly from a live December edition. No historical portal rate is inferred.",
        "",
        "Official reference https://media.api.sf.gov/documents/BIC_Meeting_04-15-26_Item_4b.pdf",
        "Current dashboard https://www.sf.gov/permit-performance-metrics",
        "",
    ]
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--snapshot", type=Path, default=Path("data/sf/2026-12-06"))
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[1]
    try:
        outputs = build(root, args.snapshot)
        different = []
        for path, content in outputs.items():
            if args.check:
                if not path.exists() or path.read_text(encoding="utf-8") != content:
                    different.append(str(path.relative_to(root)))
            else:
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(content, encoding="utf-8")
        if different:
            print("Reports differ: " + ", ".join(different), file=sys.stderr)
            return 1
    except (OSError, ValueError, KeyError) as exc:
        print(f"reports: {exc}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
