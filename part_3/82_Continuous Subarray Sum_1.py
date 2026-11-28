class Solution:
    def checkSubarraySum(self, nums, k):
        remainder_map = {0: -1}
        prefix_sum = 0

        for i, num in enumerate(nums):
            prefix_sum += num
            if k != 0 :
                remainder = prefix_sum % k 
            else:
                prefix_sum

            if remainder in remainder_map:
                if i - remainder_map[remainder] >= 2:
                    return True
            else:
                remainder_map[remainder] = i

        return False

nums = [23,2,4,6,7]
k = 6
a = Solution()
print(a.checkSubarraySum(nums, k))


# | **Aspect**            | **Value**                                                                |
# | --------------------- | ------------------------------------------------------------------------ |
# | **Algorithm**         | Prefix Sum with Hash Map                                                 |
# | **Approach**          | Remainder Tracking for Subarray Sums                                     |
# | **Technique**         | Hash Map for Efficient Lookups                                          |
# | **Time Complexity**   | `O(n)` (where n is the number of elements in the array)                  |
# | **Space Complexity**  | `O(min(n, k))` (for the hash map storing remainders)                     |
# Greedy + Hash Map
