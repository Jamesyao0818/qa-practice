"""Tests for log_checker.py. Run with: pytest -v"""
import pytest

from log_checker import check_log, count_errors


def make_log(tmp_path, lines):
    """Write the given lines into a temporary log file and return its path."""
    log = tmp_path / "test.log"
    log.write_text("\n".join(lines) + "\n")
    return log


def test_counts_error_lines(tmp_path):
    log = make_log(tmp_path, [
        "2026-12-09 10:00:01 INFO [api] user=1 GET /orders 200 120ms",
        "2026-12-09 10:00:02 ERROR [db] user=2 connection refused",
        "2026-12-09 10:00:03 ERROR [payment] user=3 timeout after 500ms",
    ])
    assert count_errors(log) == 2


def test_clean_log_passes(tmp_path):
    log = make_log(tmp_path, [
        "2026-12-09 10:00:01 INFO [api] user=1 GET /orders 200 120ms",
    ])
    assert check_log(log, max_errors=0) == "PASS"


def test_too_many_errors_fails(tmp_path):
    log = make_log(tmp_path, [
        "2026-12-09 10:00:02 ERROR [db] user=2 connection refused",
        "2026-12-09 10:00:03 ERROR [db] user=2 connection refused",
    ])
    assert check_log(log, max_errors=1) == "FAIL"


@pytest.mark.parametrize("limit, expected", [
    (1, "FAIL"),   # just below: 2 errors > 1
    (2, "PASS"),   # exactly at the limit
    (3, "PASS"),   # just above
])
def test_boundary_values(tmp_path, limit, expected):
    log = make_log(tmp_path, [
        "2026-12-09 10:00:02 ERROR [db] user=2 connection refused",
        "2026-12-09 10:00:03 ERROR [db] user=2 connection refused",
    ])
    assert check_log(log, max_errors=limit) == expected


def test_missing_file_raises_error():
    with pytest.raises(FileNotFoundError):
        check_log("does-not-exist.log", max_errors=10)


def test_negative_limit_is_rejected(tmp_path):
    log = make_log(tmp_path, ["2026-12-09 10:00:01 INFO [api] ok"])
    with pytest.raises(ValueError):
        check_log(log, max_errors=-5)


def test_error_word_in_message_is_not_an_error(tmp_path):
    # An INFO line that merely MENTIONS the word ERROR is not an error.
    log = make_log(tmp_path, [
        "2026-12-09 10:00:01 INFO [api] user=1 GET /help?topic=ERROR 200 80ms",
        "2026-12-09 10:00:02 ERROR [db] user=2 connection refused",
    ])
    assert count_errors(log) == 1
