class Solution:
    def minCut(self, s: str) -> int:
        n = len(s)

        # isPal[i][j] = True if s[i:j+1] is palindrome
        isPal = [[False] * n for _ in range(n)]

        # Fill palindrome table
        for i in range(n - 1, -1, -1):
            for j in range(i, n):
                if s[i] == s[j] and (j - i <= 2 or isPal[i + 1][j - 1]):
                    isPal[i][j] = True

        # dp[i] = minimum cuts for s[0:i+1]
        dp = [0] * n

        for i in range(n):
            if isPal[0][i]:
                dp[i] = 0
            else:
                dp[i] = i  # Maximum possible cuts
                for j in range(1, i + 1):
                    if isPal[j][i]:
                        dp[i] = min(dp[i], dp[j - 1] + 1)

        return dp[-1]

s = "aab"
sol = Solution()
print(sol.minCut(s))