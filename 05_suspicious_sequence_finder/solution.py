"""Suspicious Sequence Finder — detect potential account takeover."""
from collections import defaultdict
from dataclasses import dataclass


@dataclass
class Transaction:
    user: str
    timestamp: float
    location: str


def find_suspicious_users(
    transactions: list[Transaction], min_locations: int, timeframe: float
) -> set[str]:
    """Find users with transactions in >= min_locations distinct locations within timeframe.

    Args:
        transactions: List of transactions with user, timestamp, location.
        min_locations: Minimum number of distinct locations to flag as suspicious.
        timeframe: Maximum time window to consider.

    Returns:
        Set of suspicious user identifiers.
    """
    by_user: dict[str, list[Transaction]] = defaultdict(list)
    for tx in transactions:
        by_user[tx.user].append(tx)

    suspicious: set[str] = set()

    for user, txns in by_user.items():
        txns.sort(key=lambda t: t.timestamp)
        for i in range(len(txns)):
            locations: set[str] = set()
            j = i
            while j < len(txns) and txns[j].timestamp - txns[i].timestamp <= timeframe:
                locations.add(txns[j].location)
                j += 1
            if len(locations) >= min_locations:
                suspicious.add(user)
                break

    return suspicious
