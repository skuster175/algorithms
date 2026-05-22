"""Duplicate Transaction Detector."""
from dataclasses import dataclass


@dataclass
class Transaction:
    id: str
    timestamp: float
    amount: float


def detect_duplicates(transactions: list[Transaction]) -> dict[str, float]:
    """Detect duplicate transaction IDs and return earliest duplicate timestamp per ID.

    Args:
        transactions: List of Transaction objects.

    Returns:
        Dict mapping duplicate transaction ID to its earliest duplicate timestamp.
    """
    seen: dict[str, float] = {}
    duplicates: dict[str, float] = {}

    for tx in transactions:
        if tx.id in seen:
            if tx.id not in duplicates or tx.timestamp < duplicates[tx.id]:
                duplicates[tx.id] = tx.timestamp
        else:
            seen[tx.id] = tx.timestamp

    return duplicates
