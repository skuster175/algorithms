"""Tests for Suspicious Sequence Finder."""
from solution import Transaction, find_suspicious_users


def test_no_suspicious():
    txns = [
        Transaction("alice", 1.0, "NYC"),
        Transaction("alice", 2.0, "NYC"),
    ]
    assert find_suspicious_users(txns, 2, 5.0) == set()


def test_suspicious_rapid_location_change():
    txns = [
        Transaction("alice", 1.0, "NYC"),
        Transaction("alice", 2.0, "London"),
        Transaction("alice", 3.0, "Tokyo"),
    ]
    assert find_suspicious_users(txns, 3, 5.0) == {"alice"}


def test_outside_timeframe():
    txns = [
        Transaction("bob", 1.0, "NYC"),
        Transaction("bob", 100.0, "London"),
        Transaction("bob", 200.0, "Tokyo"),
    ]
    assert find_suspicious_users(txns, 3, 5.0) == set()


def test_multiple_users():
    txns = [
        Transaction("alice", 1.0, "NYC"),
        Transaction("alice", 2.0, "London"),
        Transaction("bob", 1.0, "NYC"),
        Transaction("bob", 1.5, "London"),
        Transaction("bob", 2.0, "Tokyo"),
    ]
    result = find_suspicious_users(txns, 2, 5.0)
    assert "alice" in result
    assert "bob" in result


def test_empty():
    assert find_suspicious_users([], 2, 5.0) == set()


def test_single_transaction_per_user():
    txns = [Transaction("alice", 1.0, "NYC")]
    assert find_suspicious_users(txns, 2, 5.0) == set()
