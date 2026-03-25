class Solution:
    def jump(self, nums):
        n = len(nums)
        self.min_jumps = float('inf')

        def dfs(index, jumps):
            # If exceeds current best, prune
            if jumps >= self.min_jumps:
                return

            # If reached last index
            if index >= n - 1:
                self.min_jumps = min(self.min_jumps, jumps)
                return
            
            # Try all possible jumps
            for step in range(1, nums[index] + 1):
                dfs(index + step, jumps + 1)

        dfs(0, 0)
        return self.min_jumps


# Test
nums = [2,3,1,1,4]
print(Solution().jump(nums))

# | **Aspect**            | **Value**                                                                |
# | --------------------- | ------------------------------------------------------------------------ |
# | **Algorithm**         | Depth-First Search (DFS) with Pruning                                    |
# | **Approach**          | Recursive Backtracking                                                   |
# | **Technique**         | DFS with early stopping to avoid unnecessary paths                      |
# | **Time Complexity**   | Exponential in worst case, but improved with pruning                    |
# | **Space Complexity**  | O(n) due to recursion stack                                             |

# | **Optimized?**        | Partially – uses pruning to reduce search space                          |
# | **Problem Type**      | Backtracking, DFS                                                      |
# | **Input Constraints** | `1 <= nums.length <= 10^4`, `0 <= nums[i] <= 1000`                       |