from collections import deque

class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        lands = set()
        for r in range(len(grid)):
            for c in range(len(grid[0])):
                if grid[r][c] == 1:
                    lands.add((r, c))
        
        def count_area(r, c):
            rows, cols = len(grid), len(grid[0])
            queue = deque()
            visited = set()
            queue.append((r, c))
            visited.add((r, c))
            directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]

            area = 0
            while queue:
                for _ in range(len(queue)):
                    r, c = queue.popleft()
                    lands.remove((r, c))
                    area += 1
                    for dr, dc in directions:
                        nr, nc = r + dr, c + dc
                        if (min(nr, nc) < 0 or nr == rows or nc == cols or
                            grid[nr][nc] != 1 or (nr, nc) in visited):
                            continue
                        queue.append((nr, nc))
                        visited.add((nr, nc))
            return area
        
        maximum = 0
        while land := next(iter(lands), None):
            area = count_area(*land)
            if area > maximum:
                maximum = area
        
        return maximum





        