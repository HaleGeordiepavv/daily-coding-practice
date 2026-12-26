"""Day 20: greedy interval scheduling (sort by end time, take what fits)."""


def max_non_overlapping(intervals):
    """Most intervals you can keep without overlap.

    Greedy choice: always take the interval that ends earliest among those
    that still fit. Ending early can never hurt -- it leaves the most room
    for everything after it, so some optimal schedule starts with it.
    Touching intervals ([1, 2] and [2, 3]) do not count as overlapping.
    """
    chosen = []
    last_end = None
    for start, end in sorted(intervals, key=lambda iv: (iv[1], iv[0])):
        if last_end is None or start >= last_end:
            chosen.append((start, end))
            last_end = end
    return chosen


def min_removals(intervals):
    """Fewest intervals to delete so the rest do not overlap."""
    return len(intervals) - len(max_non_overlapping(intervals))


def merge_intervals(intervals):
    """Merge overlapping/touching intervals into disjoint blocks.

    Same sort, opposite question: instead of picking a subset, sweep by
    start time and extend the current block while the next interval
    begins before the block ends.
    """
    merged = []
    for start, end in sorted(intervals):
        if merged and start <= merged[-1][1]:
            merged[-1] = (merged[-1][0], max(merged[-1][1], end))
        else:
            merged.append((start, end))
    return merged


if __name__ == "__main__":
    ivs = [(1, 3), (2, 4), (3, 5), (0, 6), (5, 7), (8, 9), (5, 9)]
    assert max_non_overlapping(ivs) == [(1, 3), (3, 5), (5, 7), (8, 9)]
    assert min_removals(ivs) == 3
    assert max_non_overlapping([]) == []
    assert min_removals([]) == 0
    # Sorting by start (or by length) would fail here; earliest end wins.
    assert max_non_overlapping([(0, 10), (1, 2), (2, 3), (3, 4)]) == [
        (1, 2), (2, 3), (3, 4)]
    assert merge_intervals([(1, 3), (2, 6), (8, 10), (15, 18)]) == [
        (1, 6), (8, 10), (15, 18)]
    assert merge_intervals([(1, 4), (4, 5)]) == [(1, 5)]
    assert merge_intervals([]) == []
    print("All greedy interval checks passed.")
    print(f"max_non_overlapping({ivs}) = {max_non_overlapping(ivs)}")
