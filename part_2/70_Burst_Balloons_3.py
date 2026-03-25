class Solution:
    def maxCoins(self, nums):
        nums = [1] + nums + [1]

        def dfs(arr):
            if len(arr) <= 2:  # only boundaries left
                return 0
            max_coins = 0
            for i in range(1, len(arr) - 1):
                coins = arr[i - 1] * arr[i] * arr[i + 1]
                new_arr = arr[:i] + arr[i + 1:]
                max_coins = max(max_coins, coins + dfs(new_arr))
            return max_coins

        return dfs(nums)

nums = [3,1,5,8]
print(Solution().maxCoins(nums)) 


# | **Aspect**           | **Details**                                                |
# | -------------------- | ---------------------------------------------------------- |
# | **Approach**         | Brute Force Recursion                                      |
# | **Number of States** | Factorial growth (`O(n!)`) since we try all burst orders   |
# | **Time Complexity**  | `O(n!)` → extremely slow for `n > 10`                      |
# | **Space Complexity** | `O(n)` recursion depth                                     |
# | **Why Inefficient**  | Recomputes the same subproblems many times; no memoization |
