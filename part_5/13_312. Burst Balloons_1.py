class Solution:
    def maxCoins(self, nums) -> int:

        nums = [1] + nums + [1]
        n = len(nums)

        dp = [[0] * n for _ in range(n)]

        # gap = distance between boundaries
        for gap in range(2, n):

            for i in range(n - gap):

                j = i + gap

                # Choose the last balloon to burst
                for k in range(i + 1, j):

                    coins = (
                        dp[i][k]
                        + dp[k][j]
                        + nums[i] * nums[k] * nums[j]
                    )

                    dp[i][j] = max(dp[i][j], coins)

        return dp[0][n - 1]

nums = [3, 1, 5, 8]
print(Solution().maxCoins(nums))