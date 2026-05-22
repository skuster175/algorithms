"""Tests for Trie Autocomplete."""
from solution import Trie


def test_insert_search():
    t = Trie()
    t.insert("apple")
    assert t.search("apple") is True
    assert t.search("app") is False


def test_starts_with():
    t = Trie()
    t.insert("apple")
    assert t.starts_with("app") is True
    assert t.starts_with("b") is False


def test_autocomplete():
    t = Trie()
    for word in ["apple", "app", "application", "banana", "apply"]:
        t.insert(word)
    results = t.autocomplete("app")
    assert results == ["app", "apple", "application", "apply"]


def test_autocomplete_limit():
    t = Trie()
    for word in ["a", "ab", "abc", "abcd", "abcde"]:
        t.insert(word)
    results = t.autocomplete("a", limit=3)
    assert len(results) == 3


def test_autocomplete_no_match():
    t = Trie()
    t.insert("hello")
    assert t.autocomplete("x") == []


def test_empty_trie():
    t = Trie()
    assert t.search("anything") is False
    assert t.autocomplete("a") == []


def test_single_char_words():
    t = Trie()
    t.insert("a")
    t.insert("b")
    assert t.search("a") is True
    assert t.autocomplete("") == ["a", "b"]
