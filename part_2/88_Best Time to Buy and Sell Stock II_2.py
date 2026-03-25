
class Solution:
    def maxProfit(self, prices):
        n = len(prices)
        # memo[i][holding] → max profit from day i with holding state
        memo = [[-1] * 2 for _ in range(n)]

        def dp(i, holding):
            if i == n:
                return 0
            if memo[i][holding] != -1:
                return memo[i][holding]

            if holding == 0:
                # Option 1: Buy
                buy = -prices[i] + dp(i + 1, 1)
                # Option 2: Skip
                skip = dp(i + 1, 0)
                memo[i][holding] = max(buy, skip)
            else:
                # Option 1: Sell
                sell = prices[i] + dp(i + 1, 0)
                # Option 2: Hold
                hold = dp(i + 1, 1)
                memo[i][holding] = max(sell, hold)

            return memo[i][holding]

        return dp(0, 0)  # start at day 0, not holding stock


sol = Solution()
print(sol.maxProfit([7,1,5,3,6,4]))  # Output: 7
# print(sol.maxProfit([1,2,3,4,5]))    # Output: 4
# print(sol.maxProfit([7,6,4,3,1]))    # Output: 0



# | Aspect               | Details                                                      |
# | -------------------- | ------------------------------------------------------------ |
# | **Algorithm**        | Dynamic Programming (Top-Down Memoization, State Machine DP) |
# | **Approach**         | Recursion + memoization with states `(day, holding)`         |
# | **Time Complexity**  | `O(n)`                                                       |
# | **Space Complexity** | `O(n)` (memo table + recursion stack)                        |
