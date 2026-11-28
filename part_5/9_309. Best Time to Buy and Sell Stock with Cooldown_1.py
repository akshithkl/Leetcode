from typing import List

class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        n = len(prices)
        memo = {}

        def dp(i, can_buy):
            if i >= n:
                return 0

            if (i, can_buy) in memo:
                return memo[(i, can_buy)]

            if can_buy:
                buy = -prices[i] + dp(i + 1, False)
                skip = dp(i + 1, True)

                memo[(i, can_buy)] = max(buy, skip)

            else:
                sell = prices[i] + dp(i + 2, True)
                hold = dp(i + 1, False)

                memo[(i, can_buy)] = max(sell, hold)

            return memo[(i, can_buy)]

        return dp(0, True) 


prices = [1, 2, 3, 0, 2]
print(Solution().maxProfit(prices))