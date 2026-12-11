from collections import deque

class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        lands = set()
        for r in range(len(grid)):
            for c in range(len(grid[0])):
                if grid[r][c] == "1":
                    lands.add((r, c))
        def bfs(r, c):
            rows, cols = len(grid), len(grid[0])
            queue = deque()
            visited = set()
            queue.append((r, c))
            visited.add((r, c))
            directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
            while queue:
                for _ in range(len(queue)):
                    r, c = queue.popleft()
                    lands.remove((r, c))
                    for dr, dc in directions:
                        nr, nc = r + dr, c + dc
                        if (min(nr, nc) < 0 or rows == nr or cols == nc or
                            grid[nr][nc] == "0" or (nr, nc) in visited):
                            continue
                        queue.append((nr, nc))
                        visited.add((nr, nc))

        count = 0
        while land := next(iter(lands), None):
            count += 1
            r, c = land
            bfs(r, c)

        return count



        