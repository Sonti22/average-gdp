#!/usr/bin/env python3
"""
Macroeconomic data report script.
Reads CSV files and prints reports (e.g. average-gdp) to console.
"""
import argparse
import csv
import sys
from pathlib import Path

from tabulate import tabulate

from reports import get_report_runner, list_report_names


def load_csv_rows(file_paths: list[str]) -> list[dict[str, str]]:
    """Read all CSV files and return combined list of rows as dicts."""
    rows: list[dict[str, str]] = []
    for path in file_paths:
        with open(path, newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                rows.append(row)
    return rows


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Generate macroeconomic reports from CSV data files."
    )
    parser.add_argument(
        "--files",
        nargs="+",
        required=True,
        metavar="FILE",
        help="Paths to CSV data files (one or more).",
    )
    parser.add_argument(
        "--report",
        required=True,
        metavar="NAME",
        help="Report name (e.g. average-gdp).",
    )
    args = parser.parse_args()

    if not args.files:
        print("Error: --files requires at least one file path.", file=sys.stderr)
        return 1

    report_name = args.report.strip().lower()
    runner = get_report_runner(report_name)
    if runner is None:
        print(
            f"Error: unknown report '{args.report}'. "
            f"Available: {', '.join(list_report_names())}.",
            file=sys.stderr,
        )
        return 1

    missing = [p for p in args.files if not Path(p).is_file()]
    if missing:
        print(f"Error: file(s) not found: {', '.join(missing)}", file=sys.stderr)
        return 1

    try:
        rows = load_csv_rows(args.files)
    except OSError as e:
        print(f"Error reading files: {e}", file=sys.stderr)
        return 1

    table_str = runner(rows)
    print(table_str)
    return 0


if __name__ == "__main__":
    sys.exit(main())
