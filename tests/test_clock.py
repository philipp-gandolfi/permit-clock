"""SYNTHETIC inputs exercise contract and regression boundaries."""

import csv
import io
import json
import re
from datetime import date, timedelta
from pathlib import Path

import pytest
from hypothesis import given
from hypothesis import strategies as st

from permit_clock.check import RULES, check
from permit_clock.cli import main
from permit_clock.contract import FIELDS, Export, InputError, RawRow, _read_csv
from permit_clock.measure import duration, elapsed, percentile, summarize
from permit_clock.profiles.sf import normalize

ROOT = Path(__file__).resolve().parents[1]


def row(**changes: str) -> dict[str, str]:
    values = dict.fromkeys(FIELDS, "")
    values.update(
        record_id="synthetic-1",
        jurisdiction="synthetic-city",
        source_id="synthetic",
        observation="permit",
        permit_type="synthetic",
        permit_family="synthetic",
        submitted_date="2026-01-02",
        issued_date="2026-01-10",
    )
    values.update(changes)
    return values


def export(*rows: dict[str, str]) -> Export:
    return Export(
        "SYNTHETIC.csv",
        date(2026, 2, 1),
        True,
        [RawRow(i + 3, value) for i, value in enumerate(rows)],
    )


@pytest.mark.parametrize(
    ("changes", "code"),
    [
        ({"submitted_date": ""}, "PC-001"),
        ({"paid_date": "2026-02-30"}, "PC-001"),
        ({"paid_date": "20260103"}, "PC-001"),
        ({"issued_date": "2026-01-01"}, "PC-002"),
        ({"issued_date": "2026-02-02"}, "PC-004"),
        ({"fee_due_date": "2026-01-05", "paid_date": "2026-01-04"}, "PC-005"),
        ({"payment_required": "yes"}, "PC-006"),
        ({"permit_type": "unknown"}, "PC-007"),
        ({"source_excluded": "yes"}, "PC-008"),
        ({"source_business_days": "-1.0"}, "PC-009"),
        ({"source_business_days": "nan"}, "PC-001"),
        ({"source_business_days": "inf"}, "PC-001"),
        ({"jurisdiction": "unescaped|token"}, "PC-001"),
    ],
)
def test_rules(changes: dict[str, str], code: str) -> None:
    assert code in {i.code for i in check(export(row(**changes))).issues}


def test_decimal_source_days() -> None:
    checked = check(export(row(source_business_days="2.0")))
    assert not checked.error_lines
    assert duration(checked.rows[0], "total", "source-business") == 2


def test_duplicate_exclusion_is_order_invariant() -> None:
    a, b = row(), row(issued_date="2026-01-08")
    for rows in [(a, b), (b, a)]:
        checked = check(export(*rows))
        assert checked.error_lines == {3, 4}
        assert all(s.n == 0 for s in summarize(checked))


def test_scope_keys_by_source() -> None:
    assert not check(export(row(), row(source_id="other"))).error_lines


def test_union_of_applicant_intervals() -> None:
    checked = check(
        export(
            row(
                complete_date="2026-01-03",
                first_comment_date="2026-01-04",
                resubmitted_date="2026-01-08",
                fee_due_date="2026-01-06",
                paid_date="2026-01-09",
            )
        )
    )
    assert duration(checked.rows[0], "city_only", "calendar") == 3


def test_unknown_payment_remains_blank() -> None:
    checked = check(export(row()))
    metrics = summarize(checked)
    assert all(
        s.n == 0
        for s in metrics
        if s.stretch in {"payment", "city_only"} or s.variant == "payment-removed"
    )
    assert next(s for s in metrics if s.stretch == "total" and s.variant == "inclusive").median == 8


def test_open_permit_has_unassigned_month() -> None:
    assert all(
        s.month == "unassigned" and s.n == 0 for s in summarize(check(export(row(issued_date=""))))
    )


def test_exclusion_denominators() -> None:
    checked = check(
        export(
            row(),
            row(record_id="synthetic-2", source_excluded="yes"),
            row(record_id="synthetic-3", issued_date=""),
            row(record_id="synthetic-4", paid_date="bad"),
        )
    )
    metrics = [s for s in summarize(checked) if s.stretch == "total" and s.variant == "inclusive"]
    assert sum(s.total for s in metrics) == 4
    assert sum(s.n for s in metrics) == 1
    assert all(s.total == s.n + s.errors + s.source_excluded + s.missing for s in metrics)


def text_file(rows: list[dict[str, str]]) -> str:
    stream = io.StringIO(newline="")
    stream.write("# SYNTHETIC\n# as_of: 2026-02-01\n")
    writer = csv.DictWriter(stream, fieldnames=FIELDS, lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    return stream.getvalue()


def test_physical_line_after_multiline_record() -> None:
    text = text_file([row(event_basis="two\nlines"), row(record_id="synthetic-2")])
    result = _read_csv(io.StringIO(text), "SYNTHETIC.csv")
    assert [r.line for r in result.rows] == [4, 6]


@pytest.mark.parametrize(
    "text",
    [
        '# as_of: 2026-02-01\n"unterminated',
        "# as_of:\na,b\n",
        "a,b\n",
        "# as_of: 2026-01-01\n# as_of: 2026-02-01\na,b\n",
    ],
)
def test_unreadable_file(text: str) -> None:
    with pytest.raises(InputError):
        _read_csv(io.StringIO(text), "SYNTHETIC.csv")


def test_wrong_width_is_row_error() -> None:
    parsed = _read_csv(io.StringIO(text_file([]) + "a,b\n"), "SYNTHETIC.csv")
    assert check(parsed).error_lines == {4}


def test_cli_exit_codes(tmp_path: Path) -> None:
    path = tmp_path / "SYNTHETIC.csv"
    path.write_text(text_file([row()]))
    assert main(["check", str(path)]) == 0
    path.write_text(text_file([row(issued_date="2026-01-01")]))
    assert main(["measure", str(path)]) == 1
    assert main(["check", str(tmp_path / "missing.csv")]) == 2


def test_calendar_holidays_are_explicit() -> None:
    start, end = date(2026, 1, 2), date(2026, 1, 5)
    assert elapsed(start, end, "calendar", frozenset()) == 3
    assert elapsed(start, end, "weekdays", frozenset()) == 1
    assert elapsed(start, end, "weekdays", frozenset({end})) == 0


@given(st.lists(st.integers(min_value=0, max_value=1000), min_size=1, max_size=30))
def test_percentiles_are_order_independent(values: list[int]) -> None:
    assert min(values) <= percentile(values, 0.75) <= percentile(values, 0.9) <= max(values)
    assert percentile(values, 0.75) == percentile(list(reversed(values)), 0.75)


@given(st.integers(min_value=0, max_value=5000))
def test_elapsed_date_boundaries(days: int) -> None:
    start = date(2000, 1, 1)
    assert elapsed(start, start + timedelta(days=days), "calendar", frozenset()) == days


def test_completeness_is_a_letter_and_work_completion_is_separate() -> None:
    normalized = normalize(
        "tyz3-vt28",
        {
            "recordid": "synthetic-1",
            "recordtype": "Doors, siding, windows permit",
            "submitted_date": "2026-01-02T12:01:01.000",
            "completed_date": "2026-01-03T10:00:00.000",
            "submit_to_issue_biz": "2.0",
        },
    )
    assert normalized["complete_date"] == ""
    assert normalized["payment_required"] == ""
    assert normalized["submitted_date"] == "2026-01-02"


def test_rule_titles_match_readme_and_contract() -> None:
    contract_text = "".join(
        (ROOT / "contract" / name).read_text()
        for name in ("permit-clock.contract.yaml", "published-metrics.contract.yaml")
    )
    readme = (ROOT / "README.md").read_text()
    for code, rule in RULES.items():
        assert f"| `{code}` | {rule.severity} | {rule.title} |" in readme
        assert f"{code}:" in contract_text
        assert f"title: {rule.title}" in contract_text


def test_claim_references_exist() -> None:
    folder = ROOT / "case-studies/san-francisco-2026"
    ledger = (folder / "claims-ledger.md").read_text()
    ids = set(re.findall(r"\| (SF-[0-9]+) \|", ledger))
    for path in [ROOT / "README.md", folder / "README.md"]:
        assert set(re.findall(r"\[(SF-[0-9]+)\]", path.read_text())) <= ids


def test_schema_required_fields_match_csv_contract() -> None:
    schema = json.loads((ROOT / "contract/permit-clock.schema.json").read_text())
    assert set(schema["required"]) == set(FIELDS)
    assert set(schema["properties"]) == set(FIELDS)


def test_repeated_findings_are_counted_once_and_lines_are_capped() -> None:
    from permit_clock.report import LINE_LIMIT, check_report

    rows = [row(record_id=f"synthetic-{i}", payment_required="yes") for i in range(25)]
    checked = check(export(*rows))
    report = check_report(checked)
    assert "| `PC-006` | warning | `paid_date` |" in report
    assert "| 25 | 3 | 27 |" in report
    assert sum(ln.startswith("| `PC-006`") for ln in report.splitlines()) == 1
    line_rows = [ln for ln in report.splitlines() if re.match(r"^\| \d+ \| `PC-006`", ln)]
    assert len(line_rows) == LINE_LIMIT
    assert f"Not listed: {25 - LINE_LIMIT:,} further lines" in report
    full = check_report(checked, all_lines=True)
    assert len([ln for ln in full.splitlines() if re.match(r"^\| \d+ \| `PC-006`", ln)]) == 25
    assert "Not listed" not in full


def test_clean_file_reports_no_findings() -> None:
    from permit_clock.report import check_report

    assert "No findings." in check_report(check(export(row())))


@pytest.mark.parametrize("command", ["check", "measure"])
@pytest.mark.parametrize("alias", ["same", "relative", "symlink", "hardlink"])
def test_a_report_never_overwrites_its_input(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, command: str, alias: str
) -> None:
    import os

    path = tmp_path / "SYNTHETIC.csv"
    path.write_text(text_file([row()]))
    before = path.read_bytes()
    if alias == "same":
        target = path
    elif alias == "relative":
        monkeypatch.chdir(tmp_path)
        target = Path(".") / "SYNTHETIC.csv"
    elif alias == "symlink":
        target = tmp_path / "link.md"
        target.symlink_to(path)
    else:
        target = tmp_path / "hard.md"
        os.link(path, target)
    assert main([command, str(path), "--report", str(target)]) == 2
    assert path.read_bytes() == before


def test_a_report_never_overwrites_the_holiday_file(tmp_path: Path) -> None:
    path = tmp_path / "SYNTHETIC.csv"
    path.write_text(text_file([row()]))
    holidays = tmp_path / "holidays.txt"
    holidays.write_text("2026-01-05\n")
    args = ["measure", str(path), "--days", "weekdays", "--holidays", str(holidays)]
    assert main([*args, "--report", str(holidays)]) == 2
    assert holidays.read_text() == "2026-01-05\n"
    assert main([*args, "--report", str(tmp_path / "out.md")]) == 0
