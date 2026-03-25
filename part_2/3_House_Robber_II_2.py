class Solution:
    def rob(self, nums):
        if len(nums) == 1:
            return nums[0]
        # Rob houses either excluding first or last house (circular condition)
        return max(self.helper(nums, 1, {}), self.helper(nums, 0, len(nums) - 2, {}))
    
    # Helper for normal linear houses (top-down with memo)
    # We'll overload to handle start and end indices for flexibility
    def helper(self, nums, start, end=None, memo=None):
        if memo is None:
            memo = {}
        if end is None:
            end = len(nums) - 1
        
        # Base cases
        if start > end:
            return 0
        if start in memo:
            return memo[start]

        # Choose to rob current house or skip it
        rob_current = nums[start] + self.helper(nums, start + 2, end, memo)
        skip_current = self.helper(nums, start + 1, end, memo)

        memo[start] = max(rob_current, skip_current)
        return memo[start]


nums = [1, 2, 3, 1]
print(Solution().rob(nums))


# | Property             | Value                                       |
# | -------------------- | ------------------------------------------- |
# | **Algorithm Type**   | Dynamic Programming (Top-Down, Memoization) |
# | **Optimization**     | Memoization to avoid repeated computation   |
# | **Time Complexity**  | `O(n)`                                      |
# | **Space Complexity** | `O(n)` for recursion stack + memo storage   |
