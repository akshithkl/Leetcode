class Solution(object):
    def coinChange(self, coins, amount):
        dp = [amount + 1 ] * (amount + 1)
        dp[0] = 0

        for a in range(1, amount + 1):
            for c in coins:
                if a - c >= 0:
                    dp[a] = min(dp[a], 1 + dp[a - c])
        
        if dp[amount] != amount + 1 :
            return dp[amount] 
        else:
            return -1

coins = [3,2,5]
amount = 11

# coins = [2]
# amount = 3

sol = Solution()
print(sol.coinChange(coins, amount))


# Time Complexity: O(amount * len(coins))

# Space Complexity: O(amount)

# Example:
# For coins = [1, 2, 5] and amount = 11:

# Time: O(11 × 3) = O(33)

# Space: O(12) → for dp[0...11]

# | Item             | Value                    |
# | ---------------- | ------------------------ |
# | **Technique**    | Dynamic Programming      |
# | **Approach**     | Bottom-up Tabulation     |
# | **Category**     | Unbounded Knapsack       |
# | **Optimization** | Minimize number of coins |
# | **Time**         | O(amount × len(coins))   |
# | **Space**        | O(amount)                |
