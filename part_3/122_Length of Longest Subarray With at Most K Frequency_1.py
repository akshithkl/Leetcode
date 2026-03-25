class Solution:
    def maxSubarrayLength(self, nums, k):
        freq = {}
        left = 0
        max_len = 0

        for right in range(len(nums)):

            if nums[right] in freq:
                freq[nums[right]] += 1
            else:
                freq[nums[right]] = 1

            while freq[nums[right]] > k:
                freq[nums[left]] -= 1
                left += 1

            max_len = max(max_len, right - left + 1)

        return max_len


nums = [1,4,4,3]
k = 1
solution = Solution()
print(solution.maxSubarrayLength(nums, k))

# | Aspect               | Value                                      |
# | -------------------- | ------------------------------------------ |
# | **Problem Type**     | Longest Valid Subarray / Constraint Window |
# | **Array Type**       | Variable Size Sliding Window               |
# | **Algorithm**        | Sliding Window + HashMap (Frequency Count)|
# | **Approach**         | Expand window, shrink when freq > k       |
# | **Technique**        | Two Pointers + Frequency Tracking         |
# | **Time Complexity**  | O(n)                                      |
# | **Space Complexity** | O(n)                                      |