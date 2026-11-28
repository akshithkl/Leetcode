
class Solution:
    def maxProfit(self, prices):
        n = len(prices)

        if n == 0:
            return 0

        hold = [0] * n
        sold = [0] * n
        rest = [0] * n

        # Day 0 initialization
        hold[0] = -prices[0]
        sold[0] = 0
        rest[0] = 0

        # Build DP from day 1 to n-1
        for i in range(1, n):

            hold[i] = max(
                hold[i-1],
                rest[i-1] - prices[i]
            )

            sold[i] = hold[i-1] + prices[i]

            rest[i] = max(
                rest[i-1],
                sold[i-1]
            )

        return max(sold[n-1], rest[n-1])


prices = [1, 2, 3, 0, 2]
print(Solution().maxProfit(prices))
