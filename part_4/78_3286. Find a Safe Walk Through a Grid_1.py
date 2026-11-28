from collections import deque
from math import inf

class Solution:
    def findSafeWalk(self, grid, health: int) -> bool:
        m, n = len(grid), len(grid[0])
        dist = [[inf] * n for _ in range(m)]
        dist[0][0] = grid[0][0]

        dq = deque([(0, 0)])
        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]

        while dq:
            r, c = dq.popleft()
            if (r, c) == (m - 1, n - 1):
                continue

            for dr, dc in directions:
                nr, nc = r + dr, c + dc
                if nr < 0 or nr >= m or nc < 0 or nc >= n:
                    continue

                cost = dist[r][c] + grid[nr][nc]
                if cost < dist[nr][nc]:
                    dist[nr][nc] = cost
                    # if grid[nr][nc] == 0:
                    #     dq.appendleft((nr, nc))
                    # else:
                    #     dq.append((nr, nc))
                    dq.appendleft((nr, nc))

        return health - dist[m - 1][n - 1] >= 1

grid = [[0,1,0,0,0],[0,1,0,1,0],[0,0,0,1,0]]
health = 1
sol = Solution()
print(sol.findSafeWalk(grid, health))