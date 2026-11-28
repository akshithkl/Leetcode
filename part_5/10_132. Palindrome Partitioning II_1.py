class Solution:
    def minCut(self, s: str) -> int:
        n = len(s)

        # Step 1: Build palindrome grid
        palindrome = [[False] * n for _ in range(n)]

        for i in range(n - 1, -1, -1):
            for j in range(i, n):
                if s[i] == s[j] and (j - i <= 2 or palindrome[i + 1][j - 1]):
                    palindrome[i][j] = True

        # Step 2: Minimum partition DP
        dp = [float('inf')] * (n + 1)
        dp[0] = 0

        for i in range(1, n + 1):
            for j in range(i):
                if palindrome[j][i - 1]:
                    dp[i] = min(dp[i], dp[j] + 1)

        # Pieces - 1 = cuts
        return dp[n] - 1

s = "aabb"
print(Solution().minCut(s))