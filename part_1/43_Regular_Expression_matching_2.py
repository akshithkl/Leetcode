class Solution:
    def isMatch(self, s: str, p: str) -> bool:
        m = len(s)
        n = len(p)

        dp = [[False] * (n + 1) for _ in range(m + 1)]

        # Base case
        dp[0][0] = True

        # Empty string can match patterns like a*, a*b*, a*b*c*
        for j in range(2, n + 1):
            if p[j - 1] == '*':
                dp[0][j] = dp[0][j - 2]

        # Bottom-up DP
        for i in range(1, m + 1):
            for j in range(1, n + 1):

                # Character match or dot
                if p[j - 1] == '.' or p[j - 1] == s[i - 1]:
                    dp[i][j] = dp[i - 1][j - 1]

                # Star
                elif p[j - 1] == '*':

                    # Zero occurrences
                    dp[i][j] = dp[i][j - 2]

                    # One or more occurrences
                    if p[j - 2] == '.' or p[j - 2] == s[i - 1]:
                        dp[i][j] = dp[i][j] or dp[i - 1][j]

        return dp[m][n]



sol = Solution()

s = "aa"
p = "a*"

result = sol.isMatch(s, p)

print(result)