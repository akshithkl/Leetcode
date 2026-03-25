class Solution:
    def maxProfit(self, prices) -> int:
        profit = 0

        for i in range(1, len(prices)):
            if prices[i] > prices[i - 1]:
                profit += (prices[i] - prices[i - 1])
            
        return profit

sol = Solution()
print(sol.maxProfit([7,1,5,3,6,4]))  # Output: 7
# print(sol.maxProfit([1,2,3,4,5]))    # Output: 4
# print(sol.maxProfit([7,6,4,3,1]))    # Output: 0


# Algorithm Technique
# Greedy → take profit whenever you see an increasing sequence.

# Time Complexity:  O(n) (one pass through prices)
# Space Complexity: O(1) (only profit variable)