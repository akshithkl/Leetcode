class Solution:
    def smallerNumbersThanCurrent(self, nums):
        result = []
        for i in range(len(nums)):
            count = 0
            for j in range(len(nums)):
                if nums[j] < nums[i]:
                    count += 1
            result.append(count)
        return result


nums = [8, 1, 2, 2, 3]
sol = Solution()
print(sol.smallerNumbersThanCurrent(nums))  # ✅ Output: [4, 0, 1, 1, 3]

#  Brute Force Nested Loop
# | Complexity         | Value  | Reason                                         |
# | ------------------ | ------ | ---------------------------------------------- |
# | Time               | O(n^2) | Nested loops over the input array              |
# | Space              | O(1)   | No extra space used apart from output array    |
# |Algorithm          | Brute Force Nested Loop                          |
# |Approach         | Direct Comparison of Each Element               |
# |Technique        | Two Nested Loops                                 |
