import heapq
class Solution:
    def minimumOperations(self, nums) -> int:
        seen = set()

        for n in nums:
            if n != 0:
                seen.add(n)
        
        return len(seen)

nums = [1,5,0,3,5]
print(Solution().minimumOperations(nums))

        
