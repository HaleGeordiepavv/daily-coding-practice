"""Day 21: backtracking (permutations, subsets, N-queens count)."""


def permutations(nums):
    """All orderings of nums, built by choose -> recurse -> undo.

    At each depth, try every unused value; mark it used, recurse, then
    unmark. The undo step is the whole trick: one shared `path` list
    explores the entire search tree without copying at every node.
    """
    result, path, used = [], [], [False] * len(nums)

    def dfs():
        if len(path) == len(nums):
            result.append(list(path))
            return
        for i, x in enumerate(nums):
            if not used[i]:
                used[i] = True
                path.append(x)
                dfs()
                path.pop()
                used[i] = False

    dfs()
    return result


def subsets(nums):
    """All subsets: at each index, branch on take it or skip it."""
    result, path = [], []

    def dfs(start):
        result.append(list(path))
        for i in range(start, len(nums)):
            path.append(nums[i])
            dfs(i + 1)
            path.pop()

    dfs(0)
    return result


def count_n_queens(n):
    """Number of ways to place n non-attacking queens on an n x n board.

    One queen per row; prune a column as soon as it shares a column or
    either diagonal with an earlier queen, so dead branches die early
    instead of at the leaf.
    """
    cols, diag_down, diag_up = set(), set(), set()
    count = 0

    def dfs(row):
        nonlocal count
        if row == n:
            count += 1
            return
        for col in range(n):
            if col in cols or (row - col) in diag_down or (row + col) in diag_up:
                continue
            cols.add(col)
            diag_down.add(row - col)
            diag_up.add(row + col)
            dfs(row + 1)
            cols.remove(col)
            diag_down.remove(row - col)
            diag_up.remove(row + col)

    dfs(0)
    return count


if __name__ == "__main__":
    perms = permutations([1, 2, 3])
    assert len(perms) == 6
    assert sorted(perms) == [
        [1, 2, 3], [1, 3, 2], [2, 1, 3],
        [2, 3, 1], [3, 1, 2], [3, 2, 1],
    ]
    assert permutations([]) == [[]]
    assert permutations([7]) == [[7]]

    subs = subsets([1, 2, 3])
    assert len(subs) == 8
    assert [] in subs and [1, 2, 3] in subs
    assert subsets([]) == [[]]

    assert count_n_queens(1) == 1
    assert count_n_queens(4) == 2
    assert count_n_queens(8) == 92

    print("All backtracking checks passed.")
