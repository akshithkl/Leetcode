class Solution:
    def combinationSum4(self, nums, target):
        def dfs(total):
            if total == target:
                return 1
            if total > target:
                return 0

            count = 0
            for num in nums:
                count += dfs(total + num)
            return count

        return dfs(0)

nums =  [1, 2, 3]
target = 4

sol = Solution()
print(sol.combinationSum4(nums, target))  # Output: 7

# Bruteforce

# | Type      | Complexity                           |
# | --------- | ------------------------------------ |
# | **Time**  | `O(n^target)` — exponential growth   |
# | **Space** | `O(target)` — max depth of recursion |
