class Solution:
    def arrayPairSum(self, nums):       
        nums.sort()
        total = 0

        for i in range(0, len(nums), 2):
            total += nums[i]  
        return total

nums = [1,4,3,2]
print(Solution().arrayPairSum(nums))
# | Property             | Value                       |
# | -------------------- | --------------------------- |
# | **Approach**         | Greedy Algorithm            |
# | **Time Complexity**  | `O(n log n)`                |
# | **Space Complexity** | `O(1)` (in-place) or `O(n)` |
# | **Technique**        | Sort + Greedy pairing       |
