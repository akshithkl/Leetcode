# bellow coin change 2 solution is edited version of coin change 1 solution
# bottum up dp solution is in coin change2 file

class Solution:
    def change(self, amount: int, coins):
        dp = [0] * (amount + 1)
        dp[0] = 1  # There's one way to make amount 0: use no coins

        for coin in coins:
            for x in range(coin, amount + 1):
                dp[x] += dp[x - coin]

        return dp[amount]

ammount = 5
coins = [1, 2, 5]
print(Solution().change(ammount, coins))  # Output: 4

# | **Aspect**             | **Details**                                                                       |
# | ---------------------- | --------------------------------------------------------------------------------- |
# | **Algorithm**          | Dynamic Programming (1D)                                                          |
# | **Approach/Technique** | Unbounded Knapsack                                                                |
# | **Time Complexity**    | **O(amount × len(coins))**                                                        |
# | **Space Complexity**   | **O(amount)**                                                                     |
# | **Key Idea**           | Each coin expands possible ways to reach sums without counting permutations twice |
