class Solution(object):
    def rob(self, nums):
        arr = [0] * len(nums)
        arr[0] = nums[0]
        arr[1] = max(nums[0], nums[1])
        for i in range(2, len(nums)):
            arr[i] = max(arr[i-1], arr[i-2] + nums[i])
        return arr[-1]

nums = [2,7,9,3,1, 8]
    
sol = Solution()
print(sol.rob(nums))
