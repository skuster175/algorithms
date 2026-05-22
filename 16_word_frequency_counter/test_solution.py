"""Tests for Word Frequency Counter."""
from solution import word_frequency


def test_basic():
    result = word_frequency("the cat sat on the mat", 2)
    assert result[0] == ("the", 2)


def test_case_insensitive():
    result = word_frequency("Hello hello HELLO")
    assert result[0] == ("hello", 3)


def test_punctuation():
    result = word_frequency("hello, world! hello.")
    assert ("hello", 2) in result


def test_top_n():
    result = word_frequency("a b c a b a", 1)
    assert result == [("a", 3)]


def test_empty():
    assert word_frequency("") == []


def test_single_word():
    assert word_frequency("test") == [("test", 1)]


def test_all_unique():
    result = word_frequency("one two three")
    assert len(result) == 3
    assert all(count == 1 for _, count in result)
