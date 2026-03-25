class Solution:
    def subarraySum(self, nums, k: int) -> int:
        prefix_sum = 0
        count = 0
        seen = {0: 1}

        for num in nums:
            prefix_sum += num

            if prefix_sum - k in seen:
                count += seen[prefix_sum - k]

            # seen[prefix_sum] = seen.get(prefix_sum, 0) + 1
            if  prefix_sum  in seen:
                seen[prefix_sum] += 1
            else: 
                seen[prefix_sum] = 1

        return count


# nums = [1,2,3]
# k = 3
nums = [1, -1, 0, 1, 2, -1, 3]
k = 3
solution = Solution()
print(solution.subarraySum(nums, k))

# | Aspect               | Value                                      |
# | -------------------- | ------------------------------------------ |
# | **Problem Type**     | Subarray Sum / Counting Problem            |
# | **Array Type**       | Integer Array (Positive, Negative, Zero)   |
# | **Algorithm**        | Prefix Sum + HashMap                       |
# | **Approach**         | Running Prefix Sum with Frequency Storage  |
# | **Technique**        | Cumulative Sum + Hashing                   |
# | **Time Complexity**  | O(n)                                       |
# | **Space Complexity** | O(n)                                       |