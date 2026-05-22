# Ledger Balance Validator

**Difficulty:** Medium

## Description
Given a series of ledger entries (debits and credits) with running balances, validate that:
1. Each running balance is correct (previous balance + credit - debit)
2. No balance goes negative (unless overdraft allowed)
3. Detect the first inconsistency and report it
4. Compute a full audit trail summary

## Purpose
Double-entry bookkeeping validation is fundamental in financial systems. Auditors need tools to verify ledger integrity. This problem tests **sequential validation**, **accumulator patterns**, and **audit trail design** — skills critical for compliance engineering.

## Pseudocode
```
function validate_ledger(entries, allow_negative=False):
    running = 0
    errors = []
    for i, entry in enumerate(entries):
        if entry.type == "credit":
            running += entry.amount
        else:
            running -= entry.amount
        if not allow_negative and running < 0:
            errors.append(NegativeBalance(i, running))
        if entry.expected_balance is not None and abs(running - entry.expected_balance) > eps:
            errors.append(BalanceMismatch(i, running, entry.expected_balance))
    return AuditResult(errors, running)
```

## Complexity
- **Time:** O(n)
- **Space:** O(e) where e = number of errors

## Key Concepts
- Sequential accumulation and validation
- Double-entry bookkeeping principles
- Tolerance-based comparison
- Audit trail generation
