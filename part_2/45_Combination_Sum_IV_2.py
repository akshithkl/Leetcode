class Solution:
    def combinationSum4(self, nums, target):
        memo = {}

        def dfs(total):
            if total == target:
                return 1
            if total > target:
                return 0
            if total in memo:
                return memo[total]

            count = 0
            for num in nums:
                count += dfs(total + num)
            memo[total] = count
            return count

        return dfs(0)
    
nums =  [1, 2, 3]
target = 4

sol = Solution()
print(sol.combinationSum4(nums, target))  # Output: 7


# | **Category**  | **Details**                                                                |
# | ------------- | -------------------------------------------------------------------------- |
# | **Algorithm** | Dynamic Programming (DP)                                                   |
# | **Approach**  | **Top-Down (Recursion with Memoization)**                                  |
# | **Technique** | DP over Target Sum — **Unbounded Knapsack (Ordered Combinations)** variant |
# | **DP Idea**   | Use DFS to explore all possible ways to reach the `target` from `0`,       |
# |               | memoizing intermediate results to avoid recomputation                      |
