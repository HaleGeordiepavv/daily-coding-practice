"""Day 17: sliding window.

Longest substring without repeating characters, plus the same
grow-and-shrink idea applied to at most k distinct characters and
finding anagrams of a pattern. Each runs in O(n) time: both window
edges only move forward, so every character enters and leaves the
window at most once.
"""


def longest_unique_substring(text):
    """Length of the longest substring with no repeated character.

    `last_seen` remembers the most recent index of each character.
    When the right edge meets a character already inside the window,
    the left edge jumps just past its previous occurrence instead of
    creeping forward one step at a time.
    """
    last_seen = {}
    left = 0
    best = 0
    for right, char in enumerate(text):
        if char in last_seen and last_seen[char] >= left:
            left = last_seen[char] + 1
        last_seen[char] = right
        best = max(best, right - left + 1)
    return best


def longest_k_distinct(text, k):
    """Length of the longest substring containing at most k distinct
    characters. The window grows on the right and shrinks from the
    left whenever a (k + 1)-th distinct character sneaks in."""
    if k <= 0:
        return 0
    counts = {}
    left = 0
    best = 0
    for right, char in enumerate(text):
        counts[char] = counts.get(char, 0) + 1
        while len(counts) > k:
            leaving = text[left]
            counts[leaving] -= 1
            if counts[leaving] == 0:
                del counts[leaving]
            left += 1
        best = max(best, right - left + 1)
    return best


def find_anagrams(text, pattern):
    """Start indices of every substring of `text` that is an anagram
    of `pattern`. A fixed-width window slides one step at a time;
    only the leaving and entering characters update the counts, so
    each step is O(1) instead of recounting the whole window."""
    if not pattern or len(pattern) > len(text):
        return []
    need = {}
    for char in pattern:
        need[char] = need.get(char, 0) + 1
    window = {}
    width = len(pattern)
    result = []
    for right, char in enumerate(text):
        window[char] = window.get(char, 0) + 1
        if right >= width:
            leaving = text[right - width]
            window[leaving] -= 1
            if window[leaving] == 0:
                del window[leaving]
        if right >= width - 1 and window == need:
            result.append(right - width + 1)
    return result


if __name__ == "__main__":
    # longest substring without repeats
    assert longest_unique_substring("abcabcbb") == 3   # "abc"
    assert longest_unique_substring("bbbbb") == 1      # "b"
    assert longest_unique_substring("pwwkew") == 3     # "wke"
    assert longest_unique_substring("") == 0
    assert longest_unique_substring("au") == 2
    assert longest_unique_substring("abba") == 2       # left edge never moves back

    # at most k distinct characters
    assert longest_k_distinct("eceba", 2) == 3         # "ece"
    assert longest_k_distinct("aa", 1) == 2
    assert longest_k_distinct("abc", 0) == 0
    assert longest_k_distinct("", 3) == 0
    assert longest_k_distinct("aabacbebebe", 3) == 7   # "cbebebe"

    # anagram windows
    assert find_anagrams("cbaebabacd", "abc") == [0, 6]
    assert find_anagrams("abab", "ab") == [0, 1, 2]
    assert find_anagrams("aaaa", "aa") == [0, 1, 2]
    assert find_anagrams("abc", "abcd") == []
    assert find_anagrams("abc", "") == []

    print("All sliding-window checks passed.")
    print('longest_unique_substring("pwwkew") =', longest_unique_substring("pwwkew"))
