"""Command-line entry point. Exit 0 clean, 1 validation errors, 2 unreadable input."""

import argparse
import sys
from pathlib import Path

from .check import check
from .contract import InputError, iso_date, read_export
from .measure import summarize
from .metrics import check_metrics, read_metrics
from .report import check_report, contract_report, measure_report, metrics_report


def same_file(first: Path, second: Path) -> bool:
    """True when two paths name one file: the same path, a symlink or a hard link."""
    try:
        if first.resolve() == second.resolve():
            return True
        return first.exists() and second.exists() and first.samefile(second)
    except OSError:
        return False


def guard_report(report: Path | None, inputs: list[Path | None]) -> None:
    """Refuse a report destination that would overwrite an input."""
    if report is None:
        return
    for source in inputs:
        if source is not None and same_file(report, source):
            raise InputError(f"report destination must differ from every input: {report}")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="permit-clock")
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("contract")
    figures = commands.add_parser(
        "metrics", help="check published figures and show them side by side"
    )
    figures.add_argument("file", type=Path)
    figures.add_argument("--report", type=Path)
    for name in ("check", "measure"):
        command = commands.add_parser(name)
        command.add_argument("file", type=Path)
        command.add_argument("--report", type=Path)
        if name == "check":
            command.add_argument(
                "--all-lines",
                action="store_true",
                help="list every line of a repeated finding, not only the first ones",
            )
        if name == "measure":
            command.add_argument(
                "--days", choices=["calendar", "source-business", "weekdays"], default="calendar"
            )
            command.add_argument("--holidays", type=Path)
    args = parser.parse_args(argv)
    try:
        if args.command == "contract":
            print(contract_report(), end="")
            return 0
        guard_report(args.report, [args.file, getattr(args, "holidays", None)])
        if args.command == "metrics":
            figures_checked = check_metrics(read_metrics(args.file))
            output = metrics_report(figures_checked)
            if args.report:
                args.report.write_text(output, encoding="utf-8")
            else:
                print(output, end="")
            return 1 if figures_checked.error_lines else 0
        checked = check(read_export(args.file))
        if args.command == "check":
            output = check_report(checked, all_lines=args.all_lines)
        else:
            holidays = (
                frozenset(
                    iso_date(line.strip())
                    for line in args.holidays.read_text().splitlines()
                    if line.strip()
                )
                if args.holidays
                else frozenset()
            )
            if holidays and args.days != "weekdays":
                raise InputError("--holidays requires --days weekdays")
            output = measure_report(checked, summarize(checked, args.days, holidays))
        if args.report:
            args.report.write_text(output, encoding="utf-8")
        else:
            print(output, end="")
        return 1 if checked.error_lines else 0
    except (OSError, ValueError) as exc:
        print(f"permit-clock: {exc}", file=sys.stderr)
        return 2
