"""SYNTHETIC published figures exercise the checks PC-100 to PC-113 and the report."""

import csv
import io
import json
import re
from pathlib import Path

import pytest

from permit_clock.check import RULES
from permit_clock.cli import main
from permit_clock.contract import Export, _read_table
from permit_clock.metrics import METRIC_FIELDS, check_metrics, read_metrics
from permit_clock.profiles import la_rebuild
from permit_clock.report import metrics_report

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data/la-rebuild/published-metrics-2026-12-06.csv"


def figure(**changes: str) -> dict[str, str]:
    values = dict.fromkeys(METRIC_FIELDS, "")
    values.update(
        metric_id="synthetic-1",
        publisher="synthetic-publisher",
        jurisdiction="synthetic-city",
        area="all",
        measure="permits_issued",
        label="Permits issued",
        kind="count",
        statistic="count",
        scope="all_permit_types",
        unit="permit",
        value="10",
        as_of="2026-12-01",
        retrieved="2026-12-06",
        source_url="https://example.org/dashboard",
    )
    values.update(changes)
    return values


def duration(**changes: str) -> dict[str, str]:
    values = figure(
        measure="days_to_permit",
        label="Average days to permit",
        kind="duration",
        statistic="mean",
        day_basis="calendar",
        start_event="application_received",
        end_event="permit_issued",
        clock_part="total",
        scope="new_residential",
        unit="",
        value="30",
    )
    values.update(changes)
    return values


def table(*rows: dict[str, str], as_of: str = "2026-12-06") -> Export:
    stream = io.StringIO(newline="")
    stream.write(f"# as_of: {as_of}\n# SYNTHETIC\n")
    writer = csv.DictWriter(stream, fieldnames=METRIC_FIELDS, lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    stream.seek(0)
    return _read_table(stream, "SYNTHETIC.csv", METRIC_FIELDS)


def codes(*rows: dict[str, str]) -> set[str]:
    return {item.code for item in check_metrics(table(*rows)).issues}


def test_complete_figures_have_no_findings() -> None:
    assert codes(figure(), duration(metric_id="synthetic-2")) == set()


@pytest.mark.parametrize(
    "changes",
    [
        {"kind": "rate"},
        {"value": "-1"},
        {"value": "ten"},
        {"source_url": "http://example.org"},
        {"day_basis": "calendar"},
        {"clock_part": "total"},
        {"statistic": "median"},
        {"retrieved": "2026-12-07"},
        {"as_of": "2026-12-07", "retrieved": "2026-12-06"},
        {"label": ""},
        {"publisher": "Not A Token"},
    ],
)
def test_unreadable_or_missing_values_are_errors(changes: dict[str, str]) -> None:
    checked = check_metrics(table(figure(**changes)))
    assert {item.code for item in checked.issues} == {"PC-100"}
    assert checked.error_lines == {4}
    assert checked.metrics == []


def test_wrong_width_is_an_error() -> None:
    stream = io.StringIO("# as_of: 2026-12-06\n" + ",".join(METRIC_FIELDS) + "\na,b\n")
    checked = check_metrics(_read_table(stream, "SYNTHETIC.csv", METRIC_FIELDS))
    assert [(i.line, i.code) for i in checked.issues] == [(3, "PC-100")]


def test_every_duplicate_is_excluded() -> None:
    checked = check_metrics(table(figure(), figure(value="11")))
    assert [(i.line, i.code) for i in checked.issues] == [(4, "PC-101"), (5, "PC-101")]
    assert checked.metrics == []


@pytest.mark.parametrize(
    ("row", "code"),
    [
        (duration(day_basis=""), "PC-102"),
        (duration(statistic=""), "PC-103"),
        (duration(start_event=""), "PC-104"),
        (duration(end_event=""), "PC-104"),
        (figure(scope=""), "PC-105"),
        (figure(as_of=""), "PC-106"),
        (figure(unit=""), "PC-107"),
    ],
)
def test_unstated_attributes(row: dict[str, str], code: str) -> None:
    assert codes(row) == {code}


def test_side_by_side_mixes() -> None:
    left = duration(metric_id="left", comparison="page", jurisdiction="city-a")
    right = duration(
        metric_id="right",
        comparison="page",
        jurisdiction="city-b",
        statistic="median",
        day_basis="business",
        scope="sfr",
    )
    assert codes(left, right) == {"PC-108", "PC-109", "PC-110"}
    # The same mix on two pages is not a side-by-side comparison.
    assert codes(left, dict(right, comparison="other-page")) == set()


def test_one_jurisdiction_with_a_subset_is_not_a_scope_mix() -> None:
    whole = duration(metric_id="whole", comparison="page", scope="all_permit_types")
    subset = duration(metric_id="subset", comparison="page", scope="sfr")
    assert codes(whole, subset) == set()


def test_republished_figure_against_its_source() -> None:
    source = duration(publisher="county", day_basis="business", value="157", scope="")
    copy = duration(
        metric_id="copy",
        publisher="state",
        reported_by="county",
        value="217",
        as_of="",
        scope="",
    )
    found = {(i.line, i.code) for i in check_metrics(table(source, copy)).issues}
    assert {(5, "PC-111"), (5, "PC-112")} <= found
    detail = next(i.detail for i in check_metrics(table(source, copy)).issues if i.code == "PC-111")
    assert "217 calendar days" in detail and "157 business days" in detail


def test_identical_republication_has_no_finding() -> None:
    source = figure(publisher="county")
    copy = figure(metric_id="copy", publisher="state", reported_by="county")
    assert codes(source, copy) == set()


def test_republished_figure_missing_at_its_source() -> None:
    copy = duration(publisher="state", reported_by="county")
    other = figure(metric_id="other", publisher="county")
    issues = check_metrics(table(copy, other)).issues
    assert [(i.code, i.field) for i in issues] == [("PC-113", "reported_by")]
    subset = figure(metric_id="subset", publisher="state", reported_by="county", scope="sfr")
    issues = check_metrics(table(subset, other)).issues
    assert [(i.code, i.field) for i in issues] == [("PC-113", "scope")]


def test_report_lists_tables_rules_and_details() -> None:
    source = duration(publisher="county", day_basis="business", value="157")
    copy = duration(metric_id="copy", publisher="state", reported_by="county", value="217")
    report = metrics_report(check_metrics(table(source, copy)))
    assert report.startswith("# Published figures side by side")
    assert "SYNTHETIC" in report
    assert "## Days to permit" in report
    assert "| `PC-111` | warning | 1 |" in report
    assert "## Details" in report
    assert "No findings." in metrics_report(check_metrics(table(figure())))


def test_cli_exit_codes(tmp_path: Path) -> None:
    good = tmp_path / "SYNTHETIC-good.csv"
    good.write_text(_text(figure()), encoding="utf-8")
    assert main(["metrics", str(good)]) == 0
    bad = tmp_path / "SYNTHETIC-bad.csv"
    bad.write_text(_text(figure(kind="rate")), encoding="utf-8")
    assert main(["metrics", str(bad), "--report", str(tmp_path / "report.md")]) == 1
    assert (tmp_path / "report.md").read_text(encoding="utf-8").startswith("# Published")
    assert main(["metrics", str(tmp_path / "missing.csv")]) == 2


def _text(*rows: dict[str, str]) -> str:
    stream = io.StringIO(newline="")
    stream.write("# as_of: 2026-12-06\n# SYNTHETIC\n")
    writer = csv.DictWriter(stream, fieldnames=METRIC_FIELDS, lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    return stream.getvalue()


def test_published_table_reads_without_errors() -> None:
    checked = check_metrics(read_metrics(DATA))
    assert checked.error_lines == set()
    assert len(checked.metrics) == len(checked.table.rows)
    # The state page labels the County figures as calendar days; the County
    # dashboard reports business days.
    by_id = {m.metric_id: m for m in checked.metrics}
    for metric_id in ("ca-lac-days-to-permit", "ca-lac-days-in-review"):
        assert "PC-111" in checked.codes(by_id[metric_id].line)
    for metric_id in ("ca-mal-days-to-permit", "ca-pas-days-to-permit", "ca-la-days-to-permit"):
        assert "PC-113" in checked.codes(by_id[metric_id].line)


def test_published_table_uses_the_profile_vocabulary() -> None:
    checked = check_metrics(read_metrics(DATA))
    for m in checked.metrics:
        assert m.publisher in la_rebuild.PUBLISHERS
        assert m.jurisdiction in la_rebuild.JURISDICTIONS
        assert m.area in la_rebuild.AREAS
        assert la_rebuild.MEASURES[m.measure] == (m.kind, m.clock_part)
        assert not m.start_event or m.start_event in la_rebuild.EVENTS
        assert not m.end_event or m.end_event in la_rebuild.EVENTS
        assert not m.scope or m.scope in la_rebuild.SCOPES
        assert not m.unit or m.unit in la_rebuild.UNITS
        assert not m.reported_by or m.reported_by in la_rebuild.PUBLISHERS
        assert m.source_url.startswith("https://")


def test_published_table_holds_no_addresses() -> None:
    text = DATA.read_text(encoding="utf-8")
    assert not re.search(r"\b\d{2,5} [A-Z][a-z]+ (St|Ave|Dr|Rd|Blvd|Way)\b", text)
    assert not re.search(r"\b\d{4}-\d{3}-\d{3}\b", text)


def test_schema_matches_the_published_figure_contract() -> None:
    schema = json.loads((ROOT / "contract/published-metric.schema.json").read_text())
    assert schema["required"] == list(METRIC_FIELDS)
    assert set(schema["properties"]) == set(METRIC_FIELDS)
    contract = (ROOT / "contract/published-metrics.contract.yaml").read_text()
    for code, rule in RULES.items():
        if code >= "PC-100":
            assert f"{code}:" in contract and f"title: {rule.title}" in contract


def test_case_study_counts_match_the_published_table() -> None:
    checked = check_metrics(read_metrics(DATA))
    rows = {code: {i.line for i in checked.issues if i.code == code} for code in RULES}
    ledger = (ROOT / "case-studies/la-fire-rebuild-2025/claims-ledger.md").read_text()
    claim = next(line for line in ledger.splitlines() if line.startswith("| LAF-013 |"))
    assert f"{len(checked.metrics)} published figures" in claim
    assert f"finds {len(rows['PC-106'])} without an as-of date" in claim
    assert f"{len(rows['PC-105'])} without a statement of which permits" in claim
    assert f"{len(rows['PC-113'])} republished figures that do not appear" in claim
    assert len(rows["PC-111"]) == 2 and "two republished figures" in claim


def test_la_claim_references_exist() -> None:
    folder = ROOT / "case-studies/la-fire-rebuild-2025"
    ids = set(re.findall(r"\| (LAF-[0-9]+) \|", (folder / "claims-ledger.md").read_text()))
    citing = [ROOT / "README.md", folder / "README.md", ROOT / "docs/rebuild-metric-definitions.md"]
    for path in citing:
        assert set(re.findall(r"\[(LAF-[0-9]+)\]", path.read_text())) <= ids


def test_independence_sentence_for_los_angeles() -> None:
    sentence = (
        "Independent open-source project. Not affiliated with or endorsed by the State of "
        "California, the County of Los Angeles, the City of Los Angeles, the City of Malibu, "
        "the City of Pasadena or any of their departments."
    )
    for name in (
        "README.md",
        "NOTICE",
        "case-studies/la-fire-rebuild-2025/README.md",
        "docs/rebuild-metric-definitions.md",
    ):
        assert sentence in " ".join((ROOT / name).read_text().split()), name


def test_metrics_report_never_overwrites_its_input(tmp_path: Path) -> None:
    import os

    path = tmp_path / "SYNTHETIC.csv"
    path.write_text(_text(figure()), encoding="utf-8")
    before = path.read_bytes()
    link = tmp_path / "hard.md"
    os.link(path, link)
    assert main(["metrics", str(path), "--report", str(path)]) == 2
    assert main(["metrics", str(path), "--report", str(link)]) == 2
    assert path.read_bytes() == before
