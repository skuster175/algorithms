"""Valid Anagram — check if two strings are anagrams."""
from collections import Counter


def is_anagram(s: str, t: str) -> bool:
    """Check if t is an anagram of s.

    Args:
        s: First string.
        t: Second string.

    Returns:
        True if t is an anagram of s.
    """
    if len(s) != len(t):
        return False
    return Counter(s) == Counter(t)


def is_anagram_manual(s: str, t: str) -> bool:
    """Manual implementation without Counter for interview practice."""
    if len(s) != len(t):
        return False
    counts: dict[str, int] = {}
    for c in s:
        counts[c] = counts.get(c, 0) + 1
    for c in t:
        counts[c] = counts.get(c, 0) - 1
        if counts[c] < 0:
            return False
    return True
