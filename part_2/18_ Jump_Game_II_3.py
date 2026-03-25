class Solution:
    def jump(self, nums):
        n = len(nums)
        memo = {}

        def dp(index):
            # If reached or passed last index → no more jumps needed
            if index >= n - 1:
                return 0

            # If already computed
            if index in memo:
                return memo[index]

            # Explore all jumps
            min_jumps = float('inf')
            for step in range(1, nums[index] + 1):
                next_index = index + step
                jumps_needed = 1 + dp(next_index)
                min_jumps = min(min_jumps, jumps_needed)

            memo[index] = min_jumps
            return min_jumps

        return dp(0)


# Test
nums = [2,3,1,1,4]
print(Solution().jump(nums))  # Output: 2


# | **Aspect**            | **Value**                                                                |
# | --------------------- | ------------------------------------------------------------------------ |
# | **Algorithm**         | Dynamic Programming with Memoization                                     |
# | **Approach**          | Top-Down Recursive with Caching                                          |
# | **Technique**         | Recursion with Memoization to avoid redundant calculations               |
# | **Time Complexity**   | O(n^2) in worst case due to nested calls, but improved with memoization |
# | **Space Complexity**  | O(n) for memoization and recursion stack                                 |

