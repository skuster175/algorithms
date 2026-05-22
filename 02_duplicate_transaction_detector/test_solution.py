"""Tests for Duplicate Transaction Detector."""
from solution import Transaction, detect_duplicates


def test_no_duplicates():
    txns = [
        Transaction("a", 1.0, 100),
        Transaction("b", 2.0, 200),
    ]
    assert detect_duplicates(txns) == {}


def test_single_duplicate():
    txns = [
        Transaction("a", 1.0, 100),
        Transaction("a", 2.0, 100),
    ]
    assert detect_duplicates(txns) == {"a": 2.0}


def test_multiple_duplicates():
    txns = [
        Transaction("a", 1.0, 100),
        Transaction("b", 2.0, 200),
        Transaction("a", 3.0, 100),
        Transaction("b", 4.0, 200),
        Transaction("a", 2.5, 100),
    ]
    result = detect_duplicates(txns)
    assert result["a"] == 2.5
    assert result["b"] == 4.0


def test_empty_list():
    assert detect_duplicates([]) == {}


def test_earliest_duplicate_selected():
    txns = [
        Transaction("x", 10.0, 50),
        Transaction("x", 5.0, 50),
        Transaction("x", 8.0, 50),
    ]
    assert detect_duplicates(txns) == {"x": 5.0}
