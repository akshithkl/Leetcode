class Solution:
    def maximumSum(self, nums):
        malorivast = nums
        
        r0, r1, r2 = [], [], []
        for num in malorivast:
            if num % 3 == 0:
                r0.append(num)
            elif num % 3 == 1:
                r1.append(num)
            else:
                r2.append(num)
        
        r0.sort(reverse=True)
        r1.sort(reverse=True)
        r2.sort(reverse=True)
        
        max_sum = 0

        if len(r0) >= 3:
            max_sum = max(max_sum, sum(r0[:3]))
        
        if len(r1) >= 3:
            max_sum = max(max_sum, sum(r1[:3]))

        if len(r2) >= 3:
            max_sum = max(max_sum, sum(r2[:3]))

        if len(r0) >= 1 and len(r1) >= 1 and len(r2) >= 1:
            max_sum = max(max_sum, r0[0] + r1[0] + r2[0])
        
        return max_sum

nums = [4,2,3,1]
sol = Solution()
print(sol.maximumSum(nums))


