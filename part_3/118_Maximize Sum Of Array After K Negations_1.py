class Solution:
    def largestSumAfterKNegations(self, nums, k: int) -> int:
        nums.sort()
        i = 0
        while i < len(nums) and k > 0 and nums[i] < 0:
            nums[i] = -nums[i]
            k -= 1
            i += 1
        
        total = sum(nums)
    
        if k % 2 == 1:
            total -= 2 * min(nums)
        
        return total
    
# nums = [2,-3,-1,5,-4]
# k = 2
nums = [4,2,3]
k = 1
solution = Solution()
print(solution.largestSumAfterKNegations(nums, k))
# | Aspect               | Value                                   |
# | -------------------- | --------------------------------------- |
# | **Problem Type**     | Greedy Optimization                     |
# | **Array Type**       | Integer Array (Positive & Negative)     |
# | **Algorithm**        | Greedy + Sorting                        |
# | **Approach**         | Sort → Flip Negatives → Adjust Minimum  |
# | **Technique**        | Greedy Selection                        |
# | **Time Complexity**  | O(n log n)                              |
# | **Space Complexity** | O(1) (Ignoring sorting space)           |