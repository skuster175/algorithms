"""Reconciliation Diff — compare two sorted ledgers."""
from dataclasses import dataclass
from enum import Enum


class ActionType(Enum):
    ADJUST = "adjust"
    MISSING = "missing"
    EXTRA = "extra"


@dataclass
class LedgerEntry:
    date: str
    amount: float


@dataclass
class ReconciliationAction:
    action: ActionType
    date: str
    value: float  # delta for adjust, amount for missing/extra


def reconcile(
    system_a: list[LedgerEntry],
    report_b: list[LedgerEntry],
    eps: float = 0.01,
) -> list[ReconciliationAction]:
    """Produce minimal reconciliation actions between two sorted ledgers.

    Args:
        system_a: Sorted ledger entries from internal system.
        report_b: Sorted ledger entries from regulator report.
        eps: Tolerance for near-equality comparison.

    Returns:
        List of reconciliation actions.
    """
    actions: list[ReconciliationAction] = []
    i, j = 0, 0

    while i < len(system_a) and j < len(report_b):
        a, b = system_a[i], report_b[j]
        if a.date == b.date:
            delta = a.amount - b.amount
            if abs(delta) > eps:
                actions.append(ReconciliationAction(ActionType.ADJUST, a.date, delta))
            i += 1
            j += 1
        elif a.date < b.date:
            actions.append(ReconciliationAction(ActionType.MISSING, a.date, a.amount))
            i += 1
        else:
            actions.append(ReconciliationAction(ActionType.EXTRA, b.date, b.amount))
            j += 1

    while i < len(system_a):
        actions.append(
            ReconciliationAction(ActionType.MISSING, system_a[i].date, system_a[i].amount)
        )
        i += 1

    while j < len(report_b):
        actions.append(
            ReconciliationAction(ActionType.EXTRA, report_b[j].date, report_b[j].amount)
        )
        j += 1

    return actions
