"""Word Frequency Counter."""
import re
from collections import Counter


def word_frequency(text: str, top_n: int | None = None) -> list[tuple[str, int]]:
    """Count word frequencies and return top N most frequent.

    Args:
        text: Input text string.
        top_n: Number of top words to return. None returns all.

    Returns:
        List of (word, count) tuples sorted by frequency descending.
    """
    words = re.findall(r"[a-zA-Z]+", text.lower())
    counts = Counter(words)
    return counts.most_common(top_n)
