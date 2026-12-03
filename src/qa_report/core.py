"""
**Step 5. `core.py`** (Lessons 5, 8). Write three functions:

- `load_results(path)` returns the rows;
   it raises `ResultsFileError`
   for a missing file or missing column.
- `summarize(rows)` returns a dict of suite name to `SuiteSummary`;
   it cleans values and rejects unknown statuses.
- `format_report(summary)` returns a list of lines, sorted by suite.
"""

import csv
from qa_report.models import ResultsFileError, SuiteSummary


REQUIRED = {"suite", "status"}


def load_results(path: str) -> list[dict[str, str]]:
    try:
        with open(path, newline="") as f:
            reader = csv.DictReader(f)
            missing = REQUIRED - set(reader.fieldnames or [])
            if missing:
                raise ResultsFileError(f"missing columns: {', '.join(sorted(missing))}")
            return list(reader)
    except FileNotFoundError as err:
        raise ResultsFileError(f"file not found: {path}") from err


def summarize(rows: list[dict[str, str]]) -> dict[str, SuiteSummary]:
    summary = {}
    for n, row in enumerate(rows, start=2):
        suite = row["suite"].strip().lower()
        status = row["status"].strip().lower()
        if status not in {"pass", "fail", "skip"}:
            raise ResultsFileError(f"line {n}: unknown status '{status}'")
        if suite not in summary:
            summary[suite] = SuiteSummary(suite)
        summary[suite].add(status)
    return summary


def format_report(summary: dict[str, SuiteSummary]) -> list[str]:
    lines = []
    for name in sorted(summary):
        s = summary[name]
        rate = s.pass_rate()
        if rate is None:
            rate_text = "n/a"
        else:
            rate_text = f"{rate:.1f}%"
        lines.append(f"{name:<10} {s.passed}/{s.total()}  {rate_text}")
    return lines
