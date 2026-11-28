class Solution:
    def climbStairs(self, n: int) -> int:
        def dfs(n):
            if n <= 2:
                return n
            
            return dfs(n-1) + dfs(n-2)
        
        res = dfs(n)
        return res


n = 5
print(Solution().climbStairs(n))  