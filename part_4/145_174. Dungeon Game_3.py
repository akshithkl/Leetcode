

from functools import lru_cache

class Solution:
    def calculateMinimumHP(self, dungeon: list[list[int]]) -> int:

        m = len(dungeon)
        n = len(dungeon[0])

        @lru_cache(None)
        def dfs(i, j):

            # Out of bounds
            if i >= m or j >= n:
                return float('inf')

            # Princess cell
            if i == m - 1 and j == n - 1:
                return max(1, 1 - dungeon[i][j])

            # Minimum health required from next cell
            need = min(dfs(i + 1, j), dfs(i, j + 1))

            # Health required before entering current cell
            return max(1, need - dungeon[i][j])

        return dfs(0, 0)

dungeon = [[-2, -3, 3], [-5, -10, 1], [10, 30, -5]]
print(Solution().calculateMinimumHP(dungeon))
