class Solution:
    def lengthOfLongestSubsequence(self, nums, target: int) -> int:
        res = []
        path = []
        n = len(nums)

        def  backtrack(i):
            if sum(path) == target:
                res.append(path.copy())
                return

            if i >= n or sum(path) > target:
                return
            
            path.append(nums[i])
            backtrack(i + 1)

            path.pop()
            backtrack(i + 1)

        backtrack(0)
        
        if not res:
            return -1
        
        maxSub  = 0
        for r in res:
            maxSub = max(maxSub, len(r))
        
        return maxSub

nums = [1, 2, 3, 4, 5]
target = 9
print(Solution().lengthOfLongestSubsequence(nums, target))
