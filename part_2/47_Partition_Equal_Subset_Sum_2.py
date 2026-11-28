class Solution:
    def canPartition(self, nums):
        total = sum(nums)
        
        # If total sum is odd, cannot split into equal subsets
        if total % 2 != 0:
            return False
        
        target = total // 2
        n = len(nums)
        
        # DP table: dp[i][j] = True if sum j is possible using first i elements
        dp = [[False]*(target+1) for _ in range(n+1)]
        
        # Base case: sum 0 is always possible
        for i in range(n+1):
            dp[i][0] = True
        
        # Fill the table
        for i in range(1, n+1):
            for j in range(1, target+1):
                if j >= nums[i-1]:
                    dp[i][j] = dp[i-1][j] or dp[i-1][j - nums[i-1]]
                else:
                    dp[i][j] = dp[i-1][j]
        
        return dp[n][target]

# Example usage

# nums = [1,5,11,5]
nums = [11,9]
print(Solution().canPartition(nums))



# 0/1 Knapsack Problem analogy:
# Algorithm → Bottom-Up DP (2D table).
# Time Complexity → O(n × target) where n = len(nums)
# Space Complexity → O(n × target)