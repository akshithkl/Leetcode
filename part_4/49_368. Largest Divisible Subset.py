class Solution:
    def largestDivisibleSubset(self, nums):
        if not nums:
            return []
    
        nums.sort()
        n = len(nums)
        
        dp = [1] * n
        parent = [-1] * n
        
        max_size = 1
        max_index = 0
        
        for i in range(n):
            for j in range(i):
                if nums[i] % nums[j] == 0 and dp[j] + 1 > dp[i]:
                    dp[i] = dp[j] + 1
                    parent[i] = j
            
            if dp[i] > max_size:
                max_size = dp[i]
                max_index = i
        
        # Reconstruct subset
        result = []
        while max_index != -1:
            result.append(nums[max_index])
            max_index = parent[max_index]
        
        return result[::-1]
                

        

        
            
nums = [1,2,2,4,4,8]
# nums = [3,17]
solution = Solution()
print(solution.largestDivisibleSubset(nums))  # Output: [1, 2]