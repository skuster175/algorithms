"""Tests for Valid Anagram."""
from solution import is_anagram, is_anagram_manual
import pytest


@pytest.mark.parametrize("func", [is_anagram, is_anagram_manual])
def test_basic_anagram(func):
    assert func("anagram", "nagaram") is True


@pytest.mark.parametrize("func", [is_anagram, is_anagram_manual])
def test_not_anagram(func):
    assert func("rat", "car") is False


@pytest.mark.parametrize("func", [is_anagram, is_anagram_manual])
def test_different_lengths(func):
    assert func("ab", "abc") is False


@pytest.mark.parametrize("func", [is_anagram, is_anagram_manual])
def test_empty_strings(func):
    assert func("", "") is True


@pytest.mark.parametrize("func", [is_anagram, is_anagram_manual])
def test_single_char(func):
    assert func("a", "a") is True
    assert func("a", "b") is False


@pytest.mark.parametrize("func", [is_anagram, is_anagram_manual])
def test_repeated_chars(func):
    assert func("aabb", "abab") is True
    assert func("aabb", "abbb") is False
