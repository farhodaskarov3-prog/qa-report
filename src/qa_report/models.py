"""
models.py (Lessons 2, 4, 5).
Write ResultsFileError,
and a dataclass SuiteSummary with name and three counters
passed, failed, skipped that default to 0.
Give it add(status), total() and pass_rate(), which returns None when nothing ran.
"""

from dataclasses import dataclass


class ResultsFileError(Exception):
    """The results file is missing or has the wrong columns."""


@dataclass
class SuiteSummary:
    name: str
    passed: int = 0
    failed: int = 0
    skipped: int = 0

    def add(self, status: str) -> None:
        if status == "pass":
            self.passed += 1
        elif status == "fail":
            self.failed += 1
        elif status == "skip":
            self.skipped += 1

    def total(self) -> int:
        return self.passed + self.failed

    def pass_rate(self) -> float | None:
        if self.total() == 0:
            return None
        return self.passed / self.total() * 100
