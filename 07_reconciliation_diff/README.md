# Reconciliation Diff

**Difficulty:** Medium-Hard

## Description
Given two large sorted lists of aggregated daily amounts from system A and a regulator's report B, produce minimal reconciliation actions: `(adjust, missing, extra)`. Handle near-equality tolerance `eps`.

Each entry is `(date, amount)`. The output actions are:
- **adjust(date, delta):** amounts differ by more than `eps`
- **missing(date, amount):** present in A but not in B
- **extra(date, amount):** present in B but not in A

## Purpose
Financial reconciliation is a core operation in banking, trading, and regulatory compliance. Differences between internal records and external reports must be identified and resolved. This problem tests **merge of sorted lists**, **tolerance-based comparison**, and **action generation**.

## Pseudocode
```
function reconcile(list_a, list_b, eps):
    actions = []
    i, j = 0, 0
    while i < len(list_a) and j < len(list_b):
        if list_a[i].date == list_b[j].date:
            delta = list_a[i].amount - list_b[j].amount
            if abs(delta) > eps:
                actions.append(Adjust(date, delta))
            i += 1; j += 1
        elif list_a[i].date < list_b[j].date:
            actions.append(Missing(list_a[i].date, list_a[i].amount))
            i += 1
        else:
            actions.append(Extra(list_b[j].date, list_b[j].amount))
            j += 1
    # handle remaining
    while i < len(list_a):
        actions.append(Missing(...))
    while j < len(list_b):
        actions.append(Extra(...))
    return actions
```

## Complexity
- **Time:** O(n + m) — single merge pass
- **Space:** O(k) where k = number of differences

## Key Concepts
- Sorted merge / two-pointer technique
- Tolerance-based floating point comparison
- Reconciliation action generation
