class Solution:
    def longestOnes(self, nums, k: int) -> int:
        left = 0

        for right in range(len(nums)):
            if nums[right] == 0:
                k -= 1

            if k < 0:
                if nums[left] == 0:
                    k += 1
                left += 1

        return len(nums) - left

nums = [1,1,1,0,0,0,1,1,1,1,0,0,0,0,0]
k = 2

sol = Solution()
print(sol.longestOnes(nums, k))