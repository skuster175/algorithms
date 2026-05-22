"""Ledger Balance Validator — double-entry bookkeeping audit."""
from dataclasses import dataclass, field
from enum import Enum


class EntryType(Enum):
    CREDIT = "credit"
    DEBIT = "debit"


@dataclass
class LedgerEntry:
    description: str
    entry_type: EntryType
    amount: float
    expected_balance: float | None = None


@dataclass
class ValidationError:
    index: int
    error_type: str
    message: str
    computed_balance: float


@dataclass
class AuditResult:
    valid: bool
    final_balance: float
    total_credits: float
    total_debits: float
    errors: list[ValidationError] = field(default_factory=list)


def validate_ledger(
    entries: list[LedgerEntry],
    initial_balance: float = 0.0,
    allow_negative: bool = False,
    tolerance: float = 0.005,
) -> AuditResult:
    """Validate a ledger and produce an audit result.

    Args:
        entries: List of ledger entries to validate.
        initial_balance: Starting balance.
        allow_negative: Whether negative balances are allowed.
        tolerance: Tolerance for balance comparison.

    Returns:
        AuditResult with validation findings.
    """
    running = initial_balance
    errors: list[ValidationError] = []
    total_credits = 0.0
    total_debits = 0.0

    for i, entry in enumerate(entries):
        if entry.amount < 0:
            errors.append(ValidationError(
                i, "negative_amount",
                f"Negative amount {entry.amount} at entry {i}",
                running,
            ))
            continue

        if entry.entry_type == EntryType.CREDIT:
            running += entry.amount
            total_credits += entry.amount
        else:
            running -= entry.amount
            total_debits += entry.amount

        if not allow_negative and running < -tolerance:
            errors.append(ValidationError(
                i, "negative_balance",
                f"Balance went negative ({running:.2f}) at entry {i}",
                running,
            ))

        if entry.expected_balance is not None:
            if abs(running - entry.expected_balance) > tolerance:
                errors.append(ValidationError(
                    i, "balance_mismatch",
                    f"Expected {entry.expected_balance:.2f}, computed {running:.2f}",
                    running,
                ))

    return AuditResult(
        valid=len(errors) == 0,
        final_balance=running,
        total_credits=total_credits,
        total_debits=total_debits,
        errors=errors,
    )
