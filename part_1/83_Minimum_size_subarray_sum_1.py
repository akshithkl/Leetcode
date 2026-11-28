class Solution(object):
    def minSubArrayLen(self, target, nums):
        l = 0
        total = 0
        res = float("inf")

        for r in range(len(nums)):
            total += nums[r]

            while total >= target:
                res = min(r - l + 1, res)
                total -= nums[l]
                l += 1
                
        return 0 if res == float("inf") else res
    
nums = [2,3,1,2,4,3]
target = 7

sol = Solution()
print(sol.minSubArrayLen(target, nums))

# | Aspect               | Value                                                                                         |
# | -------------------- | --------------------------------------------------------------------------------------------- |
# | **Problem Type**     | Minimum Length Subarray                                                                       |
# | **Array Type**       | Positive Integer Array                                                                        |
# | **Algorithm**        | Sliding Window                                                                                |
# | **Approach**         | Expand window until sum ≥ target, then shrink from the left to find the smallest valid window |
# | **Technique**        | Two Pointers + Running Sum                                                                    |
# | **Time Complexity**  | **O(n)**                                                                                      |
# | **Space Complexity** | **O(1)**                                                                                      |

