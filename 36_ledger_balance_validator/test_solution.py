"""Tests for Ledger Balance Validator."""
import pytest
from solution import validate_ledger, LedgerEntry, EntryType


def test_valid_ledger():
    entries = [
        LedgerEntry("deposit", EntryType.CREDIT, 1000, expected_balance=1000),
        LedgerEntry("payment", EntryType.DEBIT, 200, expected_balance=800),
        LedgerEntry("refund", EntryType.CREDIT, 50, expected_balance=850),
    ]
    result = validate_ledger(entries)
    assert result.valid is True
    assert result.final_balance == pytest.approx(850)


def test_balance_mismatch():
    entries = [
        LedgerEntry("deposit", EntryType.CREDIT, 1000, expected_balance=1000),
        LedgerEntry("payment", EntryType.DEBIT, 200, expected_balance=900),  # wrong
    ]
    result = validate_ledger(entries)
    assert result.valid is False
    assert result.errors[0].error_type == "balance_mismatch"


def test_negative_balance():
    entries = [
        LedgerEntry("deposit", EntryType.CREDIT, 100),
        LedgerEntry("payment", EntryType.DEBIT, 200),
    ]
    result = validate_ledger(entries)
    assert result.valid is False
    assert result.errors[0].error_type == "negative_balance"


def test_allow_negative():
    entries = [
        LedgerEntry("deposit", EntryType.CREDIT, 100),
        LedgerEntry("payment", EntryType.DEBIT, 200),
    ]
    result = validate_ledger(entries, allow_negative=True)
    assert result.valid is True
    assert result.final_balance == pytest.approx(-100)


def test_totals():
    entries = [
        LedgerEntry("a", EntryType.CREDIT, 500),
        LedgerEntry("b", EntryType.DEBIT, 100),
        LedgerEntry("c", EntryType.CREDIT, 200),
    ]
    result = validate_ledger(entries)
    assert result.total_credits == pytest.approx(700)
    assert result.total_debits == pytest.approx(100)


def test_initial_balance():
    entries = [LedgerEntry("payment", EntryType.DEBIT, 50)]
    result = validate_ledger(entries, initial_balance=100)
    assert result.valid is True
    assert result.final_balance == pytest.approx(50)


def test_empty_ledger():
    result = validate_ledger([])
    assert result.valid is True
    assert result.final_balance == 0.0
