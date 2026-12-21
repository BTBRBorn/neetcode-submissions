class UnionFind:
    def __init__(self, n):
        self.parents = list(range(n+1))
        self.ranks = [0 for _ in range(n+1)]

    def find(self, x):
        while x != self.parents[x]:
            self.parents[x] = self.parents[self.parents[x]]
            x = self.parents[x]
        return x
    
    def union(self, x, y):
        px, py = self.find(x), self.find(y)
        if px == py:
            return False
        
        if self.ranks[px] > self.ranks[py]:
            self.parents[py] = px
        elif self.ranks[px] < self.ranks[py]:
            self.parents[px] = py
        else:
            self.parents[px] = py
            self.ranks[py] += 1
        return True

class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        UF = UnionFind(len(edges))
        for x, y in edges:
            if not UF.union(x, y):
                return [x, y]
        