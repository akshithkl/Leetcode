class Solution:
    def moveZeroes(self, nums):
        slow = 0  # pointer for the next non-zero position

        for fast in range(len(nums)):
            if nums[fast] != 0:
                nums[slow], nums[fast] = nums[fast], nums[slow]
                slow += 1

# Example usage:
nums = [0, 1, 0, 3, 12]
sol = Solution()
sol.moveZeroes(nums)
print(nums)  # Output: [1, 3, 12, 0, 0]

# Time: O(n) — one full pass through the array
# Space: O(1) — no extra space used
