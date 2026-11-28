
class Solution:
    def calculateMinimumHP(self, dungeon):
        m = len(dungeon)
        n = len(dungeon[0])

        dp = [[float('inf')] * (n + 1) for _ in range(m + 1)]

        # Base case
        dp[m][n - 1] = 1
        dp[m - 1][n] = 1

        # Bottom-right to top-left
        for r in range(m - 1, -1, -1):
            for c in range(n - 1, -1, -1):

                next_health = min(dp[r + 1][c], dp[r][c + 1])

                dp[r][c] = max(1,next_health - dungeon[r][c])

        return dp[0][0]

dungeon = [[-2, -3, 3], [-5, -10, 1], [10, 30, -5]]
print(Solution().calculateMinimumHP(dungeon))