"""Day 32: union-find (disjoint set).

Two versions:
- UnionFind: path compression + union by rank.
- NaiveConnectivity: keeps explicit component sets; used as the
  independent model in the self-test.
"""

import random


class UnionFind:
    def __init__(self, n):
        self.parent = list(range(n))
        self.rank = [0] * n
        self.components = n

    def find(self, x):
        root = x
        while self.parent[root] != root:
            root = self.parent[root]
        while self.parent[x] != root:
            self.parent[x], x = root, self.parent[x]
        return root

    def union(self, a, b):
        ra, rb = self.find(a), self.find(b)
        if ra == rb:
            return False
        if self.rank[ra] < self.rank[rb]:
            ra, rb = rb, ra
        self.parent[rb] = ra
        if self.rank[ra] == self.rank[rb]:
            self.rank[ra] += 1
        self.components -= 1
        return True

    def connected(self, a, b):
        return self.find(a) == self.find(b)


class NaiveConnectivity:
    """Independent model: one explicit set per component."""

    def __init__(self, n):
        self.sets = [{i} for i in range(n)]

    def _set_of(self, x):
        for s in self.sets:
            if x in s:
                return s
        raise KeyError(x)

    def union(self, a, b):
        sa, sb = self._set_of(a), self._set_of(b)
        if sa is sb:
            return False
        sa |= sb
        self.sets.remove(sb)
        return True

    def connected(self, a, b):
        return self._set_of(a) is self._set_of(b)

    @property
    def components(self):
        return len(self.sets)


def _self_test():
    uf = UnionFind(5)
    assert uf.components == 5
    assert uf.union(0, 1) is True
    assert uf.union(1, 2) is True
    assert uf.union(0, 2) is False
    assert uf.connected(0, 2)
    assert not uf.connected(0, 3)
    assert uf.components == 3

    rng = random.Random(20270101)
    for _ in range(300):
        n = rng.randint(1, 40)
        uf = UnionFind(n)
        ref = NaiveConnectivity(n)
        for _ in range(rng.randint(0, 120)):
            a, b = rng.randrange(n), rng.randrange(n)
            if rng.random() < 0.6:
                assert uf.union(a, b) == ref.union(a, b)
            else:
                assert uf.connected(a, b) == ref.connected(a, b)
            assert uf.components == ref.components

    print("SELFTEST_OK")


if __name__ == "__main__":
    _self_test()
