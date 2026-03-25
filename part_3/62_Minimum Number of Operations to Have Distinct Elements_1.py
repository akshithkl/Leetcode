class Solution:
    def minOperations(self, nums):
        n = len(nums)
        
        if len(set(nums)) == n:
            return 0
        
        seen = set()
        
        for i in range(n - 1, -1, -1):
            if nums[i] in seen:
                
                return (i // 3) + 1
            seen.add(nums[i])
        
        return 0

nums = [3,4,1,7,6,6,2,2,8]
sol = Solution()
print(sol.minOperations(nums))