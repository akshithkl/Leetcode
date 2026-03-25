class Solution(object):
    def coinChange(self, coins, amount):
        memo = {}  # manual memoization dictionary

        def dfs(rem):
            # Base cases
            if rem == 0:
                return 0
            if rem < 0:
                return float("inf")

            # If already computed
            if rem in memo:
                return memo[rem]

            # Try all coins
            ans = float("inf")
            for c in coins:
                res = dfs(rem - c)
                if res != float("inf"):
                    ans = min(ans, 1 + res)

            # Save in memo before returning
            memo[rem] = ans
            return ans

        result = dfs(amount)
        if result != float("inf"):
            return result
        else:
            return -1


coins = [1, 2, 5]
amount = 11
sol = Solution()
print(sol.coinChange(coins, amount))  # Output: 3 (5+5+1)


# | Aspect        | Value                                   |
# | ------------- | --------------------------------------- |
# | **Technique** | Dynamic Programming                     |
# | **Approach**  | Top-Down (Recursion + Memoization)      |
# | **Category**  | Unbounded Knapsack                      |
# | **Time**      | O(amount × len(coins))                  |
# | **Space**     | O(amount) recursion depth + memoization |
