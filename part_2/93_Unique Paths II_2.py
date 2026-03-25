
from typing import List

class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid: List[List[int]]) -> int:
        m, n = len(obstacleGrid), len(obstacleGrid[0])

        memo = {}
        def dfs(r, c):
            # Out of bounds
            if r >= m or c >= n:
                return 0
            # Obstacle
            if obstacleGrid[r][c] == 1:
                return 0
            # Reached destination
            if r == m - 1 and c == n - 1:
                return 1

            # Move right and down
            memo[(r, c)] = dfs(r + 1, c) + dfs(r, c + 1)
            return memo[(r, c)]

        return dfs(0, 0)
    

obstacleGrid = [[0,0,0],[0,1,0],[0,0,0]]
print(Solution().uniquePathsWithObstacles(obstacleGrid))


# | Aspect                      | Details                                                                                              |
# | --------------------------- | ---------------------------------------------------------------------------------------------------- |
# | **Algorithm**               | Dynamic Programming (Top-Down, DFS + Memoization)                                                    |
# | **Time Complexity**         | `O(m * n)`                                                                                           |
# | **Space Complexity**        | `O(m * n)` (memoization) + `O(m + n)` (recursion stack)                                              |
# | **Difference vs Bottom-Up** | Bottom-Up uses iteration & 1D array (`O(n)` space), Top-Down uses recursion & memo (`O(m*n)` space). |
