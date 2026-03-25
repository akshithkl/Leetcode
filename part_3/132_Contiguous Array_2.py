class Solution:
    def findMaxLength(self, nums) -> int:
        n = len(nums)
        max_len = 0

        # try all subarrays
        for i in range(n):
            zeros = 0
            ones = 0

            for j in range(i, n):
                if nums[j] == 0:
                    zeros += 1
                else:
                    ones += 1

                # check condition
                if zeros == ones:
                    max_len = max(max_len, j - i + 1)

        return max_len


nums = [0,1,1,1,1,1,0,0,0]
s = Solution()
print(s.findMaxLength(nums))

# Bruteforce
# | Aspect               | Value                                   |
# | -------------------- | --------------------------------------- |
# | **Problem Type**     | Array / Subarray Problem                |
# | **Array Type**       | Binary Array (0s and 1s)                |
# | **Algorithm**        | Brute Force (Nested Loop)               |
# | **Approach**         | Check all possible subarrays            |
# | **Technique**        | Count zeros and ones for every subarray |
# | **Time Complexity**  | O(n²)                                   |
# | **Space Complexity** | O(1)                                    |