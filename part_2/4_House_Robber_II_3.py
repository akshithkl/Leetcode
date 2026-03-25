class Solution:
    def rob(self, nums):
        if len(nums) == 1:
            return nums[0]
        # Try robbing houses excluding first or last house (circular)
        return max(self.helper(nums, 1, len(nums) - 1),
                   self.helper(nums, 0, len(nums) - 2))
    
    def helper(self, nums, start, end):
        if start > end:
            return 0
        
        # Rob current house and skip next
        rob_current = nums[start] + self.helper(nums, start + 2, end)
        # Skip current house
        skip_current = self.helper(nums, start + 1, end)
        
        return max(rob_current, skip_current)

nums = [1, 2, 3, 1]
print(Solution().rob(nums))


# | Property             | Value                    |
# | -------------------- | ------------------------ |
# | **Algorithm Type**   | Brute Force (Recursion)  |
# | **Time Complexity**  | `O(2^n)` (exponential)   |
# | **Space Complexity** | `O(n)` (recursion stack) |
