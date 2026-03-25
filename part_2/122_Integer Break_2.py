class Solution:
    def integerBreak(self, n: int) -> int:
        dp = [0] * (n + 1)
        dp[1] = 1
        
        for i in range(2, n + 1):
            for j in range(1, i):
                dp[i] = max(dp[i], j * (i - j), j * dp[i - j])
        
        return dp[n]

n = 10
print(Solution().integerBreak(n))



# Approach/Technique: Dynamic Programming (Bottom-Up Tabulation)
# Time Complexity: O(n²)
# Space Complexity: O(n)