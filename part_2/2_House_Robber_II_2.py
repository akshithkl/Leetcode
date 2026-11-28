class Solution:
    def rob(self, nums):
        if len(nums) <= 2:
            return max(nums)
            
        arr1 = nums[:-1]
        arr2 = nums[1:]
        m = len(arr1)

        dp1 = [0] * m
        dp2 = [0] * m
        dp1[0] = arr1[0]
        dp2[0] = arr2[0]
        dp1[1] = max(arr1[0], arr1[1])
        dp2[1] = max(arr2[0], arr2[1])


        for i in range(2, m):
            dp1[i] = max(dp1[i-1], dp1[i-2] + arr1[i])
        
        for i in range(2, m):
            dp2[i] = max(dp2[i-1], dp2[i-2] + arr2[i])
        
        return max(dp2[m-1], dp1[m-1])


nums = [1,2,3,1]
print(Solution().rob(nums))