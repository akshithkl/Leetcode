class Solution:
    def change(self, amount: int, coins):
        memo = {}

        def dfs(i: int, target: int) -> int:
            if target == 0:
                return 1
            if i == len(coins) or target < 0:
                return 0
            if (i, target) in memo:
                return memo[(i, target)]

            # Option 1: skip current coin
            skip = dfs(i + 1, target)
            # Option 2: take current coin
            take = dfs(i, target - coins[i])
            
            memo[(i, target)] = take + skip
            return memo[(i, target)]

        return dfs(0, amount)

amount = 5
coins = [1, 2, 5]
print(Solution().change(amount, coins))  # Output: 4

# Algorithm → Top-Down DP with Memoization (DFS + caching).
# Time Complexity → O(n × amount)
# Space Complexity → O(n × amount)


#                       (0,5)
#                   /           \
#              (1,5)             (0,4)
#             /     \           /      \
#         (2,5)    (1,3)    (1,4)     (0,3)
#        /    \    /   \    /   \     /   \
#    (3,5) (2,0) ...  ... ...  ...  (1,3) (0,2)
#                                /  \
#                            (1,2)  (0,1)
#                                   /   \
#                               (1,1)  (0,0) 
