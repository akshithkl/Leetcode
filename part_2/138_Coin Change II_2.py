def change_topdown(amount, coins):
    memo = {}
    
    def dfs(i, target):
        # Base cases
        if target == 0:
            return 1  # found a valid way
        if i == len(coins) or target < 0:
            return 0  # no way
        
        if (i, target) in memo:
            return memo[(i, target)]
        
        # Two choices: take coin[i] or skip it
        take = dfs(i, target - coins[i])  # use the same coin (unbounded)
        skip = dfs(i + 1, target)         # move to next coin
        
        memo[(i, target)] = take + skip
        return memo[(i, target)]
    
    return dfs(0, amount)

# Test
amount = 5
coins = [1, 2, 5]
print(change_topdown(amount, coins))  # Output: 4


# Algorithm → Top-Down DP with Memoization (DFS + caching).
# Time Complexity → O(n × amount)
# Space Complexity → O(n × amount)



#                       (0,5)
#                   /           \
#              (0,4)             (1,5)
#             /     \           /      \
#         (0,3)    (1,4)    (1,3)     (2,5)
#        /    \    /   \    /   \     /   \
#    (0,2) (1,3)(1,2)(2,4)(1,1)(2,3)(2,0)(3,5)
#    /   \  /  \  /  \  /  \  /  \  /  \
# (0,1)(1,2)(1,1)(2,2)(1,0)(2,1)(2,-1)(3,0)
#  /  \  /  \  /  \
#(0,0)(1,1)(1,0)(2,1)(2,0)
