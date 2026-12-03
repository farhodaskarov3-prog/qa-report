from pathlib import Path

import pytest

from qa_report.core import format_report, load_results, summarize
from qa_report.models import ResultsFileError, SuiteSummary

DATA = Path(__file__).parent / "data"


@pytest.fixture
def clean_summary():
    return summarize(load_results(DATA / "test_results.csv"))


def test_load_reads_every_row():
    rows = load_results(DATA / "test_results.csv")
    assert len(rows) == 13
    assert rows[0]["suite"] == "login"


def test_load_missing_file_raises(tmp_path):
    with pytest.raises(ResultsFileError, match="file not found"):
        load_results(tmp_path / "nope.csv")


def test_load_missing_column_raises(tmp_path):
    path = tmp_path / "bad.csv"
    path.write_text("suite,result\nlogin,pass\n")
    with pytest.raises(ResultsFileError, match="missing columns: status"):
        load_results(path)


def test_summarize_counts_per_suite(clean_summary):
    assert clean_summary["login"] == SuiteSummary("login", passed=3, failed=1)
    assert sorted(clean_summary) == ["checkout", "login", "profile", "search"]


def test_skips_are_left_out_of_total(clean_summary):
    checkout = clean_summary["checkout"]
    assert checkout.skipped == 1
    assert checkout.total() == 3


def test_messy_status_and_suite_are_cleaned():
    summary = summarize(load_results(DATA / "messy_results.csv"))
    assert summary["login"].passed == 2
    assert summary["search"] == SuiteSummary("search", passed=1, failed=1)


def test_unknown_status_raises_with_line_number():
    rows = [
        {"suite": "login", "status": "pass"},
        {"suite": "login", "status": "blocked"},
    ]
    with pytest.raises(ResultsFileError, match="line 3: unknown status 'blocked'"):
        summarize(rows)


@pytest.mark.parametrize(
    "passed, failed, expected",
    [
        (3, 1, 75.0),
        (0, 2, 0.0),
        (2, 0, 100.0),
        (2, 1, 66.67),
    ],
)
def test_pass_rate(passed, failed, expected):
    suite = SuiteSummary("any", passed=passed, failed=failed)
    assert suite.pass_rate() == pytest.approx(expected, abs=0.01)


def test_all_skipped_suite_has_no_rate():
    suite = SuiteSummary("reports", skipped=2)
    assert suite.total() == 0
    assert suite.pass_rate() is None


def test_format_report_lines(clean_summary):
    assert format_report(clean_summary) == [
        "checkout   1/3  33.3%",
        "login      3/4  75.0%",
        "profile    2/2  100.0%",
        "search     2/3  66.7%",
    ]
