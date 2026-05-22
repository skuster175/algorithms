"""Trie Autocomplete."""


class TrieNode:
    __slots__ = ("children", "is_end")

    def __init__(self) -> None:
        self.children: dict[str, "TrieNode"] = {}
        self.is_end: bool = False


class Trie:
    """Prefix tree with autocomplete support."""

    def __init__(self) -> None:
        self.root = TrieNode()

    def insert(self, word: str) -> None:
        """Insert a word into the trie."""
        node = self.root
        for ch in word:
            if ch not in node.children:
                node.children[ch] = TrieNode()
            node = node.children[ch]
        node.is_end = True

    def search(self, word: str) -> bool:
        """Check if a word exists in the trie."""
        node = self._navigate(word)
        return node is not None and node.is_end

    def starts_with(self, prefix: str) -> bool:
        """Check if any word starts with the given prefix."""
        return self._navigate(prefix) is not None

    def autocomplete(self, prefix: str, limit: int = 10) -> list[str]:
        """Return up to `limit` words starting with prefix.

        Args:
            prefix: The prefix to search for.
            limit: Maximum number of results.

        Returns:
            List of matching words, in lexicographic order.
        """
        node = self._navigate(prefix)
        if node is None:
            return []
        results: list[str] = []
        self._dfs_collect(node, prefix, results, limit)
        return results

    def _navigate(self, prefix: str) -> TrieNode | None:
        node = self.root
        for ch in prefix:
            if ch not in node.children:
                return None
            node = node.children[ch]
        return node

    def _dfs_collect(
        self, node: TrieNode, current: str, results: list[str], limit: int
    ) -> None:
        if len(results) >= limit:
            return
        if node.is_end:
            results.append(current)
        for ch in sorted(node.children):
            if len(results) >= limit:
                return
            self._dfs_collect(node.children[ch], current + ch, results, limit)
