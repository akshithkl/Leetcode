class Solution:
    def canPartition(self, nums):
        total = sum(nums)
        
        # If total sum is odd, can't partition into two equal subsets
        if total % 2 != 0:
            return False
        
        target = total // 2
        memo = {}

        def dfs(i, curr_sum):
            # If we hit the target sum, we found a valid subset
            if curr_sum == target:
                return True
            # If we overshoot or go out of bounds
            if i >= len(nums) or curr_sum > target:
                return False
            # If already computed
            if (i, curr_sum) in memo:
                return memo[(i, curr_sum)]

            # Include current number or skip it
            include = dfs(i + 1, curr_sum + nums[i])
            exclude = dfs(i + 1, curr_sum)

            memo[(i, curr_sum)] = include or exclude
            return memo[(i, curr_sum)]

        return dfs(0, 0)

nums = [1,5,11,5]
print(Solution().canPartition(nums))


# | Part                    | Description                                      |
# | ----------------------- | ------------------------------------------------ |
# | **Algorithm**           | Depth-First Search (DFS) with Memoization        |
# | **Technique**           | Recursive Backtracking                            |
# | **Data Structure Used** | Dictionary for Memoization                        |
# | **Time Complexity**   |  O(n*sum) where sum is total sum of elements     |
# | **Space Complexity**  |  O(n*sum) for memoization storage                 |


