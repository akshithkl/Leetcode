# Predict the Winner

class Solution:
    def PredictTheWinner(self, nums):
        n = len(nums)
        memo = {}

        def dfs(l, r):
            if l == r:
                return nums[l]
            if (l, r) in memo:
                return memo[(l, r)]
            
            # Player 1 chooses left or right
            pick_left = nums[l] - dfs(l+1, r)
            pick_right = nums[r] - dfs(l, r-1)
            
            memo[(l, r)] = max(pick_left, pick_right)
            return memo[(l, r)]
        
        return dfs(0, n-1) >= 0

nums = [1, 5, 2]
print(Solution().PredictTheWinner(nums))

# Interval / Partition DP

# | Approach    | Top-down recursive DP with memoization |
# Technique  | Minimax strategy with score difference   |


# | Type      | Complexity                     |
# | --------- | ------------------------------ |
# | **Time**  | O(n^2) — n = len(nums)
# | **Space** | O(n^2) for memo + O(n) stack    |
# | Feature         | Description                            |


