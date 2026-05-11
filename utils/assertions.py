from __future__ import annotations


def assert_contains_text(actual: str, expected: str) -> None:
    assert expected in actual, f"Expected '{expected}' to be present in '{actual}'."
