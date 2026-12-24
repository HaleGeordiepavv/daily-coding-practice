"""Day 18: dynamic programming basics.

Climbing stairs, house robber, and coin change. Each problem asks
for an optimum over choices, and each answer is built from answers
to smaller versions of itself: define the state, write the
transition, then fill it in order. All three keep only the values
the transition actually reads, so extra space stays O(1) or
O(amount) instead of a full table.
"""


def climb_stairs(n):
    """Ways to climb `n` stairs taking 1 or 2 steps at a time.

    ways(i) = ways(i - 1) + ways(i - 2): the last step is either a
    single from i - 1 or a double from i - 2. Only the previous two
    values are ever read, so two variables replace the table.
    """
    if n <= 2:
        return n
    prev2, prev1 = 1, 2
    for _ in range(3, n + 1):
        prev2, prev1 = prev1, prev1 + prev2
    return prev1


def house_robber(amounts):
    """Most money from houses in a row, never robbing two adjacent.

    best(i) = max(best(i - 1), best(i - 2) + amounts[i]): skip this
    house, or rob it and take the best up to two houses back.
    """
    prev2 = prev1 = 0
    for amount in amounts:
        prev2, prev1 = prev1, max(prev1, prev2 + amount)
    return prev1


def coin_change(coins, amount):
    """Fewest coins that sum to `amount`, or -1 if impossible.

    best(a) = 1 + min(best(a - coin)) over coins that fit. Amounts
    are filled from small to large, so every best(a - coin) is
    already final when best(a) is computed. Unreachable amounts keep
    the sentinel `amount + 1`, larger than any real answer.
    """
    unreachable = amount + 1
    best = [0] + [unreachable] * amount
    for target in range(1, amount + 1):
        for coin in coins:
            if coin <= target:
                best[target] = min(best[target], best[target - coin] + 1)
    return best[amount] if best[amount] != unreachable else -1


if __name__ == "__main__":
    assert climb_stairs(1) == 1
    assert climb_stairs(2) == 2
    assert climb_stairs(5) == 8
    assert climb_stairs(10) == 89

    assert house_robber([]) == 0
    assert house_robber([2, 7, 9, 3, 1]) == 12
    assert house_robber([1, 2, 3, 1]) == 4

    assert coin_change([1, 2, 5], 11) == 3
    assert coin_change([2], 3) == -1
    assert coin_change([1], 0) == 0

    print("All dynamic-programming checks passed.")
    print(f"climb_stairs(10) = {climb_stairs(10)}")
