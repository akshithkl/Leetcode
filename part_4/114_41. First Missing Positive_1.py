class Solution:
    def firstMissingPositive(self, nums) -> int:
        n = len(nums)

        # Put each number in its correct position
        for i in range(n):
            while 1 <= nums[i] <= n and nums[i] != nums[nums[i] - 1]:
                j = nums[i] - 1
                nums[i], nums[j] = nums[j], nums[i]

        # Find the first incorrect position
        for i in range(n):
            if nums[i] != i + 1:
                return i + 1

        return n + 1

nums = [3,4,-1,1]

print(Solution().firstMissingPositive(nums))
