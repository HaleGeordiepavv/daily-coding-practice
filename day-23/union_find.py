"""Day 23: Union-Find (disjoint set union).

Tracks which elements belong to the same group under merges.
Path compression flattens the tree on every lookup and union by
size keeps trees shallow, so operations are nearly O(1) amortized.
"""


class UnionFind:
    def __init__(self, n):
        self.parent = list(range(n))
        self.size = [1] * n
        self.groups = n

    def find(self, x):
        root = x
        while self.parent[root] != root:
            root = self.parent[root]
        while self.parent[x] != root:  # path compression
            self.parent[x], x = root, self.parent[x]
        return root

    def union(self, a, b):
        ra, rb = self.find(a), self.find(b)
        if ra == rb:
            return False
        if self.size[ra] < self.size[rb]:
            ra, rb = rb, ra
        self.parent[rb] = ra
        self.size[ra] += self.size[rb]
        self.groups -= 1
        return True

    def connected(self, a, b):
        return self.find(a) == self.find(b)


def count_components(n, edges):
    uf = UnionFind(n)
    for a, b in edges:
        uf.union(a, b)
    return uf.groups


if __name__ == "__main__":
    uf = UnionFind(6)
    assert uf.union(0, 1)
    assert uf.union(1, 2)
    assert not uf.union(0, 2)  # already one group
    assert uf.connected(0, 2)
    assert not uf.connected(0, 3)
    uf.union(3, 4)
    assert uf.groups == 3  # {0,1,2} {3,4} {5}
    uf.union(2, 3)
    assert uf.groups == 2
    assert count_components(5, [(0, 1), (1, 2), (3, 4)]) == 2
    assert count_components(3, []) == 3
    print("All union-find checks passed.")
