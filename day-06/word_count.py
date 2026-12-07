"""Day 6: word frequency count.

Count how often each word appears in a text, ignoring case and
punctuation, and return the words sorted by frequency (most common
first, ties broken alphabetically).
"""

import re
from collections import Counter


def word_frequencies(text: str) -> list[tuple[str, int]]:
    words = re.findall(r"[a-z0-9]+", text.lower())
    counts = Counter(words)
    return sorted(counts.items(), key=lambda item: (-item[1], item[0]))


def most_common(text: str, n: int = 3) -> list[tuple[str, int]]:
    return word_frequencies(text)[:n]


if __name__ == "__main__":
    assert word_frequencies("") == []
    assert word_frequencies("hello") == [("hello", 1)]
    assert word_frequencies("Hello hello HELLO") == [("hello", 3)]
    assert word_frequencies("the cat sat, the cat ran") == [
        ("cat", 2),
        ("the", 2),
        ("ran", 1),
        ("sat", 1),
    ]
    assert most_common("a b a c a b", 2) == [("a", 3), ("b", 2)]
    assert most_common("one two three", 5) == [
        ("one", 1),
        ("three", 1),
        ("two", 1),
    ]
    sample = "the quick brown fox jumps over the lazy dog, the fox runs"
    print(most_common(sample, 3))
    print("All word count checks passed.")
