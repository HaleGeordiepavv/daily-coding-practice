"""Day 19: 0/1 knapsack (2D DP, then 1D rolling array)."""


def knapsack_2d(weights, values, capacity):
    """dp[i][c] = best value using first i items within capacity c."""
    n = len(weights)
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        w, v = weights[i - 1], values[i - 1]
        for c in range(capacity + 1):
            dp[i][c] = dp[i - 1][c]  # skip item i
            if w <= c:
                dp[i][c] = max(dp[i][c], dp[i - 1][c - w] + v)  # take it
    return dp[n][capacity]


def knapsack_1d(weights, values, capacity):
    """Same answer, one row. Capacity must iterate backwards:
    forward would let the same item be taken repeatedly (unbounded)."""
    dp = [0] * (capacity + 1)
    for w, v in zip(weights, values):
        for c in range(capacity, w - 1, -1):
            dp[c] = max(dp[c], dp[c - w] + v)
    return dp[capacity]


def knapsack_items(weights, values, capacity):
    """Reconstruct which items achieve the optimum (walk the 2D table back)."""
    n = len(weights)
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        w, v = weights[i - 1], values[i - 1]
        for c in range(capacity + 1):
            dp[i][c] = dp[i - 1][c]
            if w <= c:
                dp[i][c] = max(dp[i][c], dp[i - 1][c - w] + v)
    chosen, c = [], capacity
    for i in range(n, 0, -1):
        if dp[i][c] != dp[i - 1][c]:
            chosen.append(i - 1)
            c -= weights[i - 1]
    return dp[n][capacity], sorted(chosen)


if __name__ == "__main__":
    w, v, cap = [2, 3, 4, 5], [3, 4, 5, 6], 5
    assert knapsack_2d(w, v, cap) == 7
    assert knapsack_1d(w, v, cap) == 7
    assert knapsack_items(w, v, cap) == (7, [0, 1])
    assert knapsack_2d([], [], 10) == 0
    assert knapsack_1d([10], [100], 5) == 0
    assert knapsack_1d([1, 2, 3], [6, 10, 12], 5) == 22
    assert knapsack_items([1, 2, 3], [6, 10, 12], 5) == (22, [1, 2])
    print("All knapsack checks passed.")
    print(f"knapsack_1d({w}, {v}, {cap}) = {knapsack_1d(w, v, cap)}")
