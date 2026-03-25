class Solution:
    def numSubarrayProductLessThanK(self, nums, k) -> int:
        count = 0
        prod = 1
        l = 0

        for r in range(len(nums)):
            prod *= nums[r]

            if prod < k:
                count += r - l + 1
            else:
                while prod >= k and l <= r:
                    prod /= nums[l]
                    l += 1
                count += r - l + 1

        return count

nums = [10,5,2,6]
k = 100

a = Solution()  
result = a.numSubarrayProductLessThanK(nums, k)
print(result)

# | Aspect               | Value                                 |
# | -------------------- | ------------------------------------- |
# | **Problem Type**     | Subarray Counting                     |
# | **Array Type**       | Unsorted, Positive Integers Only      |
# | **Algorithm**        | Sliding Window                        |
# | **Approach**         | Two Pointers (Expand & Shrink Window) |
# | **Technique**        | Maintain Running Product              |
# | **Time Complexity**  | O(n)                                  |
# | **Space Complexity** | O(1)                                  |