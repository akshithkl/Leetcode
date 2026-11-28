class Solution:
    def minInsertions(self, s: str) -> int:
        n = len(s)

        dp = [[-1] * n for _ in range(n)]

        def solve(i, j):

            # Base case
            if i >= j:
                return 0

            # Already calculated
            if dp[i][j] != -1:
                return dp[i][j]

            # Matching characters
            if s[i] == s[j]:
                dp[i][j] = solve(i + 1, j - 1)

            else:
                # Insert one character
                dp[i][j] = 1 + min(
                    solve(i + 1, j),
                    solve(i, j - 1)
                )

            return dp[i][j]

        return solve(0, n - 1)

s = "mbadm"
print(Solution().minInsertions(s))

# Time : 	O(n²)
# Space : 	O(n²)
