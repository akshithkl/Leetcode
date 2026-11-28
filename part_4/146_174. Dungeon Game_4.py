
class Solution:
    def calculateMinimumHP(self, dungeon: list[list[int]]) -> int:

        m = len(dungeon)
        n = len(dungeon[0])

        def dfs(i, j):

            # Out of bounds
            if i >= m or j >= n:
                return float('inf')

            # Princess cell
            if i == m - 1 and j == n - 1:
                return max(1, 1 - dungeon[i][j])

            # Explore right and down
            right = dfs(i, j + 1)
            down = dfs(i + 1, j)

            need = min(right, down)

            return max(1, need - dungeon[i][j])

        return dfs(0, 0)


dungeon = [[-2, -3, 3], [-5, -10, 1], [10, 30, -5]]
print(Solution().calculateMinimumHP(dungeon))
