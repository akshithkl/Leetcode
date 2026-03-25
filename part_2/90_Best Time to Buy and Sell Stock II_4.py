from typing import List

class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        n = len(prices)
        next_not_hold, next_hold = 0, 0  # dp[i+1][0], dp[i+1][1]

        for i in range(n - 1, -1, -1):
            cur_not_hold = max(-prices[i] + next_hold, next_not_hold)
            cur_hold = max(prices[i] + next_not_hold, next_hold)
            next_not_hold, next_hold = cur_not_hold, cur_hold

        return next_not_hold

sol = Solution()
print(sol.maxProfit([7,1,5,3,6,4]))  # Output: 7
# print(sol.maxProfit([1,2,3,4,5]))    # Output: 4
# print(sol.maxProfit([7,6,4,3,1]))    # Output: 0


# | Aspect               | Details                                                       |
# | -------------------- | ------------------------------------------------------------- |
# | **Algorithm**        | Dynamic Programming (Bottom-Up, Tabulation, State Machine DP) |
# | **Time Complexity**  | `O(n)`                                                        |
# | **Space Complexity** | `O(1)` with optimization              |
