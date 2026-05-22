# Word Frequency Counter

**Difficulty:** Easy

## Description
Given a text string, count the frequency of each word (case-insensitive). Return the top N most frequent words. Handle punctuation and whitespace variations.

## Purpose
Tests **hash map operations**, **string preprocessing**, and **sorting by value** — fundamental skills for text processing, log analysis, and NLP preprocessing.

## Pseudocode
```
function word_frequency(text, n):
    words = clean_and_split(text.lower())
    counts = {}
    for word in words:
        counts[word] = counts.get(word, 0) + 1
    sorted_words = sort counts by value descending
    return sorted_words[:n]
```

## Complexity
- **Time:** O(w log w) where w = unique words
- **Space:** O(w)

## Key Concepts
- Hash map frequency counting
- String normalization
- Sorting by value
