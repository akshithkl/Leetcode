class Solution:
    def findDuplicate(self, nums) -> int:
        # Step 1: Initialize tortoise and hare
        slow = nums[0]
        fast = nums[nums[0]]

        # Step 2: Find intersection point inside the cycle
        while slow != fast:
            slow = nums[slow]
            fast = nums[nums[fast]]

        # Step 3: Find entrance to the cycle
        slow = 0
        while slow != fast:
            slow = nums[slow]
            fast = nums[fast]

        return slow


nums = [1, 3, 4, 2, 2]
print(Solution().findDuplicate(nums))  # Output: 2

# Approach/Technique: Floyd's Tortoise and Hare (Cycle Detection)
# Time Complexity: O(n)
# Space Complexity: O(1)
# Note: Using two pointers (slow and fast) to detect the cycle
# Note: Once a cycle is detected, using a second pointer to find the entry point of the cycle
# Note: The duplicate number is the entry point of the cycle
# Note: This approach works because the numbers in the array can be treated as pointers to the next index, forming a linked list with a cycle due to the duplicate number
# Note: The array contains n + 1 integers where each integer is between 1 and n (inclusive), ensuring at least one duplicate
# Note: The problem guarantees that there is only one duplicate number, which simplifies the cycle detection process
