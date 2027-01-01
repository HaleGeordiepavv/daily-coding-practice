"""Day 26: Bit operations.

XOR cancels pairs (x ^ x = 0, x ^ 0 = x), so folding a list where
every value appears twice except one leaves the single. The same
trick splits two singles apart by a bit where they differ, and
n & (n - 1) clears the lowest set bit, counting bits in O(set bits).
"""


def single_number(nums):
    """The one value that appears once; all others appear twice."""
    result = 0
    for n in nums:
        result ^= n
    return result


def two_single_numbers(nums):
    """Two values appear once, the rest twice. Returns them sorted."""
    xor = single_number(nums)  # = a ^ b, nonzero since a != b
    diff_bit = xor & -xor  # lowest bit where a and b differ
    a = b = 0
    for n in nums:
        if n & diff_bit:
            a ^= n
        else:
            b ^= n
    return sorted([a, b])


def count_bits(n):
    count = 0
    while n:
        n &= n - 1
        count += 1
    return count


def is_power_of_two(n):
    return n > 0 and n & (n - 1) == 0


if __name__ == "__main__":
    assert single_number([4, 1, 2, 1, 2]) == 4
    assert single_number([7]) == 7
    assert two_single_numbers([1, 2, 1, 3, 2, 5]) == [3, 5]
    assert count_bits(0) == 0
    assert count_bits(0b1011) == 3
    assert count_bits(255) == 8
    assert is_power_of_two(16) and not is_power_of_two(18)
    assert not is_power_of_two(0)
    print("All bit-operation checks passed.")
