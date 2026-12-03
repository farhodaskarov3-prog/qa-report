from pathlib import Path

from qa_report.cli import main

DATA = Path(__file__).parent / "data"


def test_cli_prints_report_and_returns_0(capsys):
    code = main([str(DATA / "messy_results.csv")])
    assert code == 0
    assert capsys.readouterr().out.splitlines() == [
        "login      2/3  66.7%",
        "reports    0/0  n/a",
        "search     1/2  50.0%",
    ]


def test_cli_missing_file_returns_1(capsys):
    code = main(["nope.csv"])
    assert code == 1
    assert capsys.readouterr().out == "error: file not found: nope.csv\n"


def test_cli_without_arguments_returns_2(capsys):
    code = main([])
    assert code == 2
    assert "usage" in capsys.readouterr().out
