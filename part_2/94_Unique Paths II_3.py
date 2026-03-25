from typing import List

class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid: List[List[int]]) -> int:
        m, n = len(obstacleGrid), len(obstacleGrid[0])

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
            return dfs(r + 1, c) + dfs(r, c + 1)

        return dfs(0, 0)


obstacleGrid = [[0,0,0],[0,1,0],[0,0,0]]
print(Solution().uniquePathsWithObstacles(obstacleGrid))

# | Aspect               | Details                                                                                         |
# | -------------------- | ----------------------------------------------------------------------------------------------- |
# | **Algorithm**        | Brute Force (Recursive Backtracking, No Memoization)                                            |
# | **Time Complexity**  | `O(2^(m+n))` (exponential)                                                                      |
# | **Space Complexity** | `O(m + n)` (recursion depth)                                                                    |
# | **Why Inefficient**  | Recomputes overlapping subproblems many times (e.g., same `(r,c)` reached from multiple paths). |
