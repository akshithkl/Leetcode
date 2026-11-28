class Solution:
    def climbStairs(self, n: int) -> int:
        memo = {}
        def dfs(n):
            if n <= 2:
                return n

            if n in memo:
                return memo[n]
            
            a = (dfs(n-1) 
            + dfs(n-2))
            memo[n] = a
            return memo[n]
        
        res = dfs(n)
        return res


n = 5
print(Solution().climbStairs(n))  