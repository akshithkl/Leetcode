class Solution:
    def PredictTheWinner(self, nums):
        n = len(nums)
        dp = [[0] * n for _ in range(n)]
        
        # Base case: one element left
        for i in range(n):
            dp[i][i] = nums[i]
        
        # Expand window
        for length in range(2, n+1):
            for l in range(n-length+1):
                r = l + length - 1
                dp[l][r] = max(nums[l] - dp[l+1][r], nums[r] - dp[l][r-1])
        
        return dp[0][n-1] >= 0

nums = [1, 5, 2]
print(Solution().PredictTheWinner(nums))

# Interval / Partition DP
# | Approach    | Bottom-up DP with tabulation          |
# | Technique  | Minimax strategy with score difference |
# | When to Use | When problem size is medium to large   |

# Time and Space Complexity
# | Type      | Complexity                     |
# | --------- | ------------------------------ |
# | **Time**  | O(n^2) — n = len(nums)
# | **Space** | O(n^2) for dp table             |
