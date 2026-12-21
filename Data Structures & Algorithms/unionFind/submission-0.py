class UnionFind:
    
    def __init__(self, n: int):
        self.roots = list(range(n))
        self.ranks = [0 for _ in range(n)]
        self.n_components = n

    def find(self, x: int) -> int:
        while x != self.roots[x]:
            self.roots[x] = self.roots[self.roots[x]]
            x = self.roots[x]
        return x

    def isSameComponent(self, x: int, y: int) -> bool:
        return self.find(x) == self.find(y)

    def union(self, x: int, y: int) -> bool:
        px, py = self.find(x), self.find(y)
        if px == py:
            return False
        if self.ranks[px] > self.ranks[py]:
            self.roots[py] = px
        elif self.ranks[px] < self.ranks[py]:
            self.roots[px] = py
        else:
            self.roots[px] = py
            self.ranks[px] += 1
        self.n_components -= 1
        return True

    def getNumComponents(self) -> int:
        return self.n_components
