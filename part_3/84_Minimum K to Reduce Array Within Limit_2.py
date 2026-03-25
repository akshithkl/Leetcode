class Solution:
    def minimumK(self, nums):
        max_L = max(nums)
        ops = float('inf')
        count = 0


        for k in range(1, max_L + 1):
            

            for n in nums:
                op = n
                while op > 0:
                    op = op - k
                count += op
            ops = min(ops, count) 
                
        return ops
           
                


nums = [3,7,5]
print(Solution().minimumK(nums))
