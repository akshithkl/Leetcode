class Solution:
    def smallerNumbersThanCurrent(self, nums):
        mx_n = max(nums) + 1
        count = [0] * mx_n  # since max(nums) <= 100

        # Count frequency of each number
        for num in nums:
            count[num] += 1

        # Prefix sum to know how many numbers are smaller
        for i in range(1, mx_n):
            count[i] += count[i-1]

        # Build result
        # return [count[num-1] if num > 0 else 0 for num in nums]
        result = []
        for num in nums:
            if num > 0:
                result.append(count[num - 1])
            else:
                result.append(0)
        return result
    
# 🔍 Example Test
nums = [8, 1, 2, 2, 3]
sol = Solution()
print(sol.smallerNumbersThanCurrent(nums))  # ✅ Output: [4, 0, 1, 1, 3]

#  Counting Sort Approach
# | Complexity         | Value  | Reason                                         |
# | ------------------ | ------ | ---------------------------------------------- |
# | Time               | O(n)   | Single pass counting and prefix sum            |
# | Space              | O(1)   | Fixed size count array (size 101)             |
# |Algorithm          | Counting Sort                                      |
# |Approach         | Frequency Counting and Prefix Sum                 |
# |Technique        | Array Manipulation                                 |