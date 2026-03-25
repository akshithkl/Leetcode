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
s = Solution()
print(s.findDuplicate(nums))