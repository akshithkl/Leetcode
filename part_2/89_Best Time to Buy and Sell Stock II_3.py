class Solution:
    def maxProfit(self, prices) -> int:
        n = len(prices)
        dp = [[0] * 2 for _ in range(n + 1)]  # dp[n][*] = 0 (base case)

        # Fill table backwards
        for i in range(n - 1, -1, -1):
            # Not holding stock
            dp[i][0] = max(-prices[i] + dp[i + 1][1], dp[i + 1][0])
            # Holding stock
            dp[i][1] = max(prices[i] + dp[i + 1][0], dp[i + 1][1])

        return dp[0][0]  # Start at day 0, not holding stock

sol = Solution()
print(sol.maxProfit([7,1,5,3,6,4]))  # Output: 7
# print(sol.maxProfit([1,2,3,4,5]))    # Output: 4
# print(sol.maxProfit([7,6,4,3,1]))    # Output: 0


# | Aspect               | Details                                                       |
# | -------------------- | ------------------------------------------------------------- |
# | **Algorithm**        | Dynamic Programming (Bottom-Up, Tabulation, State Machine DP) |
# | **Time Complexity**  | `O(n)`                                                        |
# | **Space Complexity** | `O(n)` for DP table,           |
