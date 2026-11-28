
class Solution:
    def maximumSubarraySum(self, nums, k):
        freq = {}
        window_sum = 0
        max_sum = 0
        left = 0

        for right in range(len(nums)):

            # Add current element
            x = nums[right]
            window_sum += x
            freq[x] = freq.get(x, 0) + 1

            # Maintain window size k
            if right - left + 1 > k:
                old = nums[left]
                window_sum -= old
                freq[old] -= 1

                if freq[old] == 0:
                    del freq[old]

                left += 1

            # Check valid window
            if right - left + 1 == k:
                if len(freq) == k:
                    max_sum = max(max_sum, window_sum)

        return max_sum

nums = [1, 5, 4, 2, 9, 9, 9]
k = 3
print(Solution().maximumSubarraySum(nums, k))

# | Aspect               | Value                                      |
# | -------------------- | ------------------------------------------ |
# | Problem Type         | Fixed-Length Subarray Sum with Distinct Elements |
# | Array Type           | 1D Array                                   |
# | Algorithm            | Sliding Window + Hash Map                  |
# | Approach             | Fixed-Size Sliding Window                 |
# | Technique            | Frequency Map + Running Sum                |
# | Time Complexity      | O(n)                                       |
# | Space Complexity     | O(k)                                       |