class Solution:
    def missingNumber(self, nums):
        res = len(nums)
        for i in range(len(nums)):
            res += (i - nums[i])

        return res

nums = [9,6,4,2,3,5,7,0,1]
print(Solution().missingNumber(nums))

# | Aspect               | Value                                  |
# | -------------------- | -------------------------------------- |
# | **Time Complexity**  | O(n) (single loop over nums)           |
# | **Space Complexity** | O(1) (no extra space used)             |
# | **Technique Used**   | Arithmetic sum difference / math trick |
