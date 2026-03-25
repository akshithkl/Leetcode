class Solution:
    def canPartition(self, nums):
        total = sum(nums)
        
        # If total is odd, it cannot be partitioned into two equal subsets
        if total % 2 != 0:
            return False
        
        target = total // 2

        def dfs(i, curr_sum):
            if curr_sum == target:
                return True
            if i >= len(nums) or curr_sum > target:
                return False

            # Try including or excluding the current number
            return dfs(i + 1, curr_sum + nums[i]) or dfs(i + 1, curr_sum)

        return dfs(0, 0)
    
nums = [1, 5, 11, 5]
sol = Solution()
print(sol.canPartition(nums))  # Output: True

# Brute force

# | Type      | Complexity                   |
# | --------- | ---------------------------- |
# | **Time**  | O(2ⁿ), where n = len(nums)   |
# | **Space** | O(n) (recursion stack depth) |

