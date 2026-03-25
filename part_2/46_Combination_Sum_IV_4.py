class Solution:
    def combinationSum4(self, nums, target):
        # Create a dictionary to store number of ways to reach each total
        dp = {}
        dp[0] = 1  # Base case: there's one way to make total = 0

        # Loop through totals from 1 to target
        for total in range(1, target + 1):
            dp[total] = 0  # Initialize ways to make current total as 0

            for n in nums:
                remaining = total - n
                # If remaining is a valid sub-target we've already solved
                if remaining >= 0 and remaining in dp:
                    dp[total] += dp[remaining]

        return dp[target]

# Example usage
nums = [1, 2, 3]
target = 4

sol = Solution()
print(sol.combinationSum4(nums, target))  # Output: 7

# Dp buttom up , without built in function


# dp[1] = dp[0]            → [1]
# dp[2] = dp[1] + dp[0]    → [1,1], [2]
# dp[3] = dp[2] + dp[1] + dp[0] → [1,1,1], [1,2], [2,1], [3]
# dp[4] = dp[3] + dp[2] + dp[1] → [1,1,1,1], [1,1,2], [1,2,1], [2,1,1], [2,2], [1,3], [3,1]
