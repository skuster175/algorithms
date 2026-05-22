"""Tests for Graph Dependency & SoD Checker."""
from solution import check_sod_violations, find_minimal_removals, find_conflicts


ROLE_PERMS = {
    "approver": {"approve_payment", "view_ledger"},
    "executor": {"execute_payment", "view_ledger"},
    "auditor": {"view_ledger", "view_audit_log"},
    "admin": {"approve_payment", "execute_payment", "manage_users"},
}

CONFLICTS = [
    ("approve_payment", "execute_payment"),
]


def test_no_violation():
    user_roles = {"alice": ["approver", "auditor"]}
    result = check_sod_violations(user_roles, ROLE_PERMS, CONFLICTS)
    assert "alice" not in result


def test_violation_detected():
    user_roles = {"bob": ["approver", "executor"]}
    result = check_sod_violations(user_roles, ROLE_PERMS, CONFLICTS)
    assert "bob" in result
    assert len(result["bob"]["violations"]) == 1


def test_minimal_removal():
    user_roles = {"bob": ["approver", "executor", "auditor"]}
    result = check_sod_violations(user_roles, ROLE_PERMS, CONFLICTS)
    removals = result["bob"]["suggested_removals"]
    assert len(removals) == 1
    assert removals[0] in ["approver", "executor"]


def test_admin_conflict():
    user_roles = {"carol": ["admin"]}
    result = check_sod_violations(user_roles, ROLE_PERMS, CONFLICTS)
    assert "carol" in result


def test_multiple_users():
    user_roles = {
        "alice": ["approver"],
        "bob": ["approver", "executor"],
        "carol": ["auditor"],
    }
    result = check_sod_violations(user_roles, ROLE_PERMS, CONFLICTS)
    assert "alice" not in result
    assert "bob" in result
    assert "carol" not in result


def test_find_conflicts_direct():
    conflicts = find_conflicts(
        ["approver", "executor"], ROLE_PERMS, CONFLICTS
    )
    assert ("approve_payment", "execute_payment") in conflicts


def test_no_roles():
    user_roles = {"empty": []}
    result = check_sod_violations(user_roles, ROLE_PERMS, CONFLICTS)
    assert "empty" not in result
