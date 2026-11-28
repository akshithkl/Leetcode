class Solution:
    def lengthOfLongestSubsequence(self, nums, target: int) -> int:
        n = len(nums)

        dp = [[0] * (target + 1) for _ in range(n + 1)]

        for i in range(1, n+1):
            for j in range(1, target+1):
                dp[i][j] = dp[i-1][j]

                if j - nums[i-1] == 0:
                    dp[i][j] = max(dp[i][j], 1)
                
                elif j - nums[i-1] > 0 and dp[i-1][j-nums[i-1]] != 0:
                    dp[i][j] = max(dp[i][j], dp[i-1][j-nums[i-1]] + 1)
        
        if dp[n][target] == 0:
            return -1
        else:
            return dp[n][target]

# nums = [1, 2, 3, 4, 5]
# target = 9

nums = [4, 1, 3, 2, 1, 5]
target = 7
print(Solution().lengthOfLongestSubsequence(nums, target))
