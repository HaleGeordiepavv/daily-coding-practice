"""Day 16: two pointers.

Two-sum on a sorted array with opposing pointers, plus the same idea
applied to removing duplicates in place and checking a palindrome.
Each runs in O(n) time and O(1) extra space.
"""


def two_sum_sorted(numbers, target):
    """Return 0-based indices (i, j), i < j, with numbers[i] + numbers[j]
    == target, or None. `numbers` must be sorted ascending.

    If the current sum is too small, only moving the left pointer right
    can increase it; if too large, only moving the right pointer left
    can decrease it -- so no candidate pair is ever skipped.
    """
    left, right = 0, len(numbers) - 1
    while left < right:
        total = numbers[left] + numbers[right]
        if total == target:
            return (left, right)
        if total < target:
            left += 1
        else:
            right -= 1
    return None


def remove_duplicates_sorted(numbers):
    """Compact a sorted list in place, keeping one of each value.

    Returns the new length k; the first k entries are the unique values
    in order. `slow` marks where the next unique value goes, `fast`
    scans ahead for a value different from the last kept one.
    """
    if not numbers:
        return 0
    slow = 0
    for fast in range(1, len(numbers)):
        if numbers[fast] != numbers[slow]:
            slow += 1
            numbers[slow] = numbers[fast]
    return slow + 1


def is_palindrome(text):
    """True if `text` reads the same both ways, ignoring case and
    non-alphanumeric characters. Pointers walk in from both ends,
    skipping characters that do not count."""
    left, right = 0, len(text) - 1
    while left < right:
        while left < right and not text[left].isalnum():
            left += 1
        while left < right and not text[right].isalnum():
            right -= 1
        if text[left].lower() != text[right].lower():
            return False
        left += 1
        right -= 1
    return True


if __name__ == "__main__":
    # two-sum on a sorted array
    assert two_sum_sorted([2, 7, 11, 15], 9) == (0, 1)
    assert two_sum_sorted([2, 3, 4], 6) == (0, 2)
    assert two_sum_sorted([-3, 0, 3, 4], 0) == (0, 2)
    assert two_sum_sorted([1, 2, 3], 100) is None
    assert two_sum_sorted([], 0) is None
    assert two_sum_sorted([5], 5) is None  # one element cannot pair with itself
    assert two_sum_sorted([3, 3], 6) == (0, 1)

    # in-place dedup of a sorted list
    data = [1, 1, 2, 2, 2, 3]
    k = remove_duplicates_sorted(data)
    assert k == 3 and data[:k] == [1, 2, 3]
    data = [7, 7, 7]
    k = remove_duplicates_sorted(data)
    assert k == 1 and data[:k] == [7]
    assert remove_duplicates_sorted([]) == 0
    data = [1, 2, 3]
    assert remove_duplicates_sorted(data) == 3 and data == [1, 2, 3]

    # palindrome with opposing pointers
    assert is_palindrome("A man, a plan, a canal: Panama")
    assert is_palindrome("race a car") is False
    assert is_palindrome("")
    assert is_palindrome("a")
    assert is_palindrome("No 'x' in Nixon")

    print("All two-pointer checks passed.")
    print("two_sum_sorted([2, 7, 11, 15], 9) =", two_sum_sorted([2, 7, 11, 15], 9))
