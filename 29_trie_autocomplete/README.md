# Trie Autocomplete

**Difficulty:** Medium

## Description
Implement a Trie (prefix tree) that supports `insert(word)`, `search(word)`, `starts_with(prefix)`, and `autocomplete(prefix, limit)` returning up to `limit` words matching the prefix.

## Purpose
Tries are the backbone of autocomplete systems, spell checkers, and IP routing tables. This tests **tree construction**, **prefix traversal**, and **bounded result collection** — patterns common in search and NLP systems.

## Pseudocode
```
class TrieNode:
    children = {}
    is_end = False

class Trie:
    insert(word):
        node = root
        for char in word:
            if char not in node.children:
                node.children[char] = TrieNode()
            node = node.children[char]
        node.is_end = True

    autocomplete(prefix, limit):
        node = navigate to prefix node
        results = []
        dfs_collect(node, prefix, results, limit)
        return results
```

## Complexity
- **Time:** O(L) for insert/search, O(L + R) for autocomplete where R = results
- **Space:** O(total characters across all words)

## Key Concepts
- Trie data structure
- Prefix-based navigation
- DFS collection with limit
