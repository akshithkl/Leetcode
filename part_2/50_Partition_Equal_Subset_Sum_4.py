class Solution:
    def canPartition(self, nums):
        total = sum(nums)
        if total % 2 != 0:
            return False
        
        target = total // 2
        n = len(nums)

        # Initialize a 2D dp table
        dp = [[False] * (target + 1) for _ in range(n)]

        # Base Case: sum 0 is always achievable (by picking nothing)
        for i in range(n):
            dp[i][0] = True

        # Base Case: first element forms a subset if ≤ target
        if nums[0] <= target:
            dp[0][nums[0]] = True

        # Build the table
        for i in range(1, n):
            for t in range(1, target + 1):
                not_take = dp[i - 1][t]
                take = False
                if t >= nums[i]:
                    take = dp[i - 1][t - nums[i]]
                dp[i][t] = take or not_take

        return dp[n - 1][target]
    
nums = [1, 5, 11, 5]
sol = Solution()
print(sol.canPartition(nums)) 



# | Aspect               | Answer                                  |
# | -------------------- | --------------------------------------- |
# | **Algorithm**        | Dynamic Programming                     |
# | **Technique**        | Subset Sum using DP                     |
# | **DP Type**          | Bottom-Up (Tabulation)                  |
# | **Approach Style**   | 0/1 Knapsack-style DP                   |
# | **Time Complexity**  | `O(n × target)`                         |
# | **Space Complexity** | `O(n × target)`                         |
# | **Best Suited For**  | When checking existence of a subset sum |
