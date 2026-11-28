
class Solution:
    def maximumSubarraySum(self, nums, k):
        n = len(nums)
        max_sum = 0

        for i in range(n - k + 1):

            seen = set()
            current_sum = 0
            valid = True

            for j in range(i, i + k):

                if nums[j] in seen:
                    valid = False
                    break

                seen.add(nums[j])
                current_sum += nums[j]

            if valid:
                max_sum = max(max_sum, current_sum)

        return max_sum


nums = [1, 5, 4, 2, 9, 9, 9]
k = 3
print(Solution().maximumSubarraySum(nums, k))

# | Aspect               | Value                                      |
# | -------------------- | ------------------------------------------ |
# | Problem Type         | Fixed-Length Subarray Sum with Distinct Elements |
# | Array Type           | 1D Array                                   |
# | Algorithm            | Brute Force                                |
# | Approach             | Generate Every Fixed-Size Subarray         |
# | Technique            | Nested Loops + Set                          |
# | Time Complexity      | O(n * k)                                   |
# | Space Complexity     | O(k)                                       |
