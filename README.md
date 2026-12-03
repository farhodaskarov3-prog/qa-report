# qa-report

Reads a CSV of test results and prints the pass rate per suite.
Skipped tests are left out of the rate.

## Setup

```
python -m venv .venv
.venv\Scripts\activate
python -m pip install -e ".[dev]"
```

## Use

```
qa-report tests/data/test_results.csv
```

## Test

```
pytest
```