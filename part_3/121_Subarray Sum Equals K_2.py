class Solution:
    def subarraySum(self, nums, k: int) -> int:
        count = 0
        n = len(nums)

        # choose starting index
        for i in range(n):
            current_sum = 0

            # extend subarray
            for j in range(i, n):
                current_sum += nums[j]

                if current_sum == k:
                    count += 1

        return count


nums = [1, -1, 0, 1, 2, -1, 3]
k = 3
solution = Solution()
print(solution.subarraySum(nums, k))


# | Aspect               | Value                              |
# | -------------------- | ---------------------------------- |
# | **Problem Type**     | Subarray / Prefix Sum Problem      |
# | **Array Type**       | Integer Array (Positive + Negative)|
# | **Algorithm**        | Brute Force Traversal              |
# | **Approach**         | Nested Loop (Check all subarrays)  |
# | **Technique**        | Running Sum / Incremental Sum      |
# | **Time Complexity**  | O(n²)                              |
# | **Space Complexity** | O(1)                               |