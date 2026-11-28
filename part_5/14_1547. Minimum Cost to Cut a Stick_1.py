class Solution:
    def minCost(self, n: int, cuts: list[int]) -> int:
        cuts = [0] + cuts + [n]
        cuts.sort()

        m = len(cuts)
        dp = [[0] * m for _ in range(m)]

        # gap = distance between i and j in the DP index
        for gap in range(2, m):

            for i in range(m - gap):
                j = i + gap

                # Current stick segment length
                length = cuts[j] - cuts[i]

                dp[i][j] = float('inf')

                # Try every possible first cut
                for k in range(i + 1, j):

                    cost = (
                        length
                        + dp[i][k]
                        + dp[k][j]
                    )

                    dp[i][j] = min(dp[i][j], cost)

        return dp[0][m - 1]

n = 7
cuts = [1, 3, 4, 5]
print(Solution().minCost(n, cuts))