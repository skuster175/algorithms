# Valid Anagram

**Difficulty:** Easy

## Description
Given two strings `s` and `t`, determine if `t` is an anagram of `s`. An anagram uses the exact same characters with the same frequencies.

## Purpose
Tests **character frequency counting** using hash maps — a fundamental pattern in string processing, text analysis, and data validation. This skill transfers to detecting data permutations and verifying integrity.

## Pseudocode
```
function is_anagram(s, t):
    if len(s) != len(t):
        return False
    counts = {}
    for c in s:
        counts[c] = counts.get(c, 0) + 1
    for c in t:
        counts[c] = counts.get(c, 0) - 1
        if counts[c] < 0:
            return False
    return True
```

## Complexity
- **Time:** O(n)
- **Space:** O(1) — bounded by alphabet size

## Key Concepts
- Character frequency counting
- Hash map for constant-time lookups
- Early termination optimization
