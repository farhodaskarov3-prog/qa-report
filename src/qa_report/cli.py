"""
Write main(argv=None) that returns an exit code.
It is the only place that prints.
Then run the command three times.
"""

import sys

from qa_report.core import format_report, load_results, summarize
from qa_report.models import ResultsFileError


def main(argv: list[str] | None = None) -> int:
    args = sys.argv[1:] if argv is None else argv
    if len(args) != 1:
        print("usage: qa-report RESULTS.csv")
        return 2
    try:
        rows = load_results(args[0])
        lines = format_report(summarize(rows))
    except ResultsFileError as err:
        print(f"error: {err}")
        return 1
    for line in lines:
        print(line)
    return 0
