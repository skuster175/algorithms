"""Tests for Reconciliation Diff."""
from solution import reconcile, LedgerEntry, ActionType


def test_identical_ledgers():
    a = [LedgerEntry("2024-01-01", 100.0), LedgerEntry("2024-01-02", 200.0)]
    b = [LedgerEntry("2024-01-01", 100.0), LedgerEntry("2024-01-02", 200.0)]
    assert reconcile(a, b) == []


def test_near_equal_within_tolerance():
    a = [LedgerEntry("2024-01-01", 100.005)]
    b = [LedgerEntry("2024-01-01", 100.000)]
    assert reconcile(a, b, eps=0.01) == []


def test_adjust_action():
    a = [LedgerEntry("2024-01-01", 100.0)]
    b = [LedgerEntry("2024-01-01", 95.0)]
    actions = reconcile(a, b)
    assert len(actions) == 1
    assert actions[0].action == ActionType.ADJUST
    assert actions[0].value == 5.0


def test_missing_action():
    a = [LedgerEntry("2024-01-01", 100.0), LedgerEntry("2024-01-02", 200.0)]
    b = [LedgerEntry("2024-01-02", 200.0)]
    actions = reconcile(a, b)
    assert len(actions) == 1
    assert actions[0].action == ActionType.MISSING
    assert actions[0].date == "2024-01-01"


def test_extra_action():
    a = [LedgerEntry("2024-01-02", 200.0)]
    b = [LedgerEntry("2024-01-01", 100.0), LedgerEntry("2024-01-02", 200.0)]
    actions = reconcile(a, b)
    assert len(actions) == 1
    assert actions[0].action == ActionType.EXTRA
    assert actions[0].date == "2024-01-01"


def test_mixed_actions():
    a = [LedgerEntry("2024-01-01", 100.0), LedgerEntry("2024-01-03", 300.0)]
    b = [LedgerEntry("2024-01-02", 200.0), LedgerEntry("2024-01-03", 310.0)]
    actions = reconcile(a, b)
    assert len(actions) == 3
    assert actions[0].action == ActionType.MISSING   # 01-01
    assert actions[1].action == ActionType.EXTRA      # 01-02
    assert actions[2].action == ActionType.ADJUST     # 01-03


def test_empty_ledgers():
    assert reconcile([], []) == []


def test_one_empty():
    a = [LedgerEntry("2024-01-01", 100.0)]
    actions = reconcile(a, [])
    assert len(actions) == 1
    assert actions[0].action == ActionType.MISSING
