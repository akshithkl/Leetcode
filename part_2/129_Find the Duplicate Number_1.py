class Solution:
    def findDuplicate(self, nums) -> int:
        fast = 0
        slow = 0

        while True:
            slow = nums[slow]
            fast = nums[nums[fast]]

            if slow == fast:
                break
        
        slow2 = 0
        while True:
            slow = nums[slow]
            slow2 = nums[slow2]

            if slow == slow2:
                return slow 

nums = [1,3,4,2,2]
# nums = [3,1,3,4,2]
print(Solution().findDuplicate(nums))

# Approach/Technique: Floyd's Tortoise and Hare (Cycle Detection)
# Time Complexity: O(n)
# Space Complexity: O(1)

# Note: Using two pointers (slow and fast) to detect the cycle
# Note: Once a cycle is detected, using a second pointer to find the entry point of
