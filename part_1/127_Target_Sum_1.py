class Solution:
    def findTargetSumWays(self, nums, target: int) -> int:
        n = len(nums)
        total = sum(nums)

        if abs(target) > total:
            return 0

        offset = total
        size = 2 * total + 1

        dp = [[0] * size for _ in range(n + 1)]

        # Base case: 0 numbers -> sum 0 has 1 way
        dp[0][offset] = 1

        for i in range(1, n + 1):
            num = nums[i - 1]

            for s in range(size):
                if dp[i - 1][s] == 0:
                    continue

                # Add +
                dp[i][s + num] += dp[i - 1][s]

                # Add -
                dp[i][s - num] += dp[i - 1][s]

        return dp[n][target + offset]

nums = [1,1,1,1,1]
target = 3
print(Solution().findTargetSumWays(nums, target))
