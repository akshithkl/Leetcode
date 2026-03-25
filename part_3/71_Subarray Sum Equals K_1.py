class Solution:
    def subarraySum(self, nums, k):
        Total = 0

        def dfs(i, count):
            if count == k:
                return 1

            if i >= len(nums) or count > k:
                return 0
            
            return dfs(i+1, count + nums[i])

        for i in range(len(nums)):
            Total += dfs(i, 0)
        return Total

# nums = [1,1,1]
# k = 2

nums = [1]
k = 0

sol = Solution()
print(sol.subarraySum(nums, k))  

