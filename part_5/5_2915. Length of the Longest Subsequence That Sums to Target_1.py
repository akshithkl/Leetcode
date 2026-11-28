class Solution:
    def lengthOfLongestSubsequence(self, nums, target: int) -> int:
        n = len(nums)

        dp = [[-1] * (target + 1) for _ in range(n + 1)]

        # Base case: sum 0 using 0 elements
        dp[0][0] = 0

        for i in range(1, n + 1):
            dp[i][0] = 0

            for j in range(1, target + 1):

                # Choice 1: Skip current number
                dp[i][j] = dp[i-1][j]

                # Choice 2: Take current number
                num = nums[i-1]

                if num <= j and dp[i-1][j-num] != -1:
                    dp[i][j] = max(
                        dp[i][j],
                        dp[i-1][j-num] + 1
                    )

        return dp[n][target]

# nums = [1, 2, 3, 4, 5]
# target = 9

nums = [4, 1, 3, 2, 1, 5]
target = 7
print(Solution().lengthOfLongestSubsequence(nums, target))
