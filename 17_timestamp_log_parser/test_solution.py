"""Tests for Timestamp Log Parser."""
import pytest
from datetime import datetime, timezone
from solution import parse_timestamp, time_diff_seconds, extract_timestamp_from_log


def test_iso_8601_utc():
    dt = parse_timestamp("2024-01-15T10:30:00+0000")
    assert dt.year == 2024
    assert dt.hour == 10


def test_iso_8601_no_tz():
    dt = parse_timestamp("2024-01-15T10:30:00")
    assert dt.tzinfo == timezone.utc


def test_unix_epoch():
    dt = parse_timestamp("1700000000")
    assert dt.year == 2023


def test_common_datetime():
    dt = parse_timestamp("2024-06-15 14:30:00")
    assert dt.month == 6


def test_invalid_format():
    with pytest.raises(ValueError):
        parse_timestamp("not a date")


def test_time_diff():
    diff = time_diff_seconds("2024-01-01T00:00:00", "2024-01-01T01:00:00")
    assert diff == 3600.0


def test_extract_from_log():
    log = "[2024-01-15T10:30:00] INFO: Server started"
    dt = extract_timestamp_from_log(log)
    assert dt is not None
    assert dt.hour == 10


def test_extract_no_timestamp():
    assert extract_timestamp_from_log("no timestamp here") is None
