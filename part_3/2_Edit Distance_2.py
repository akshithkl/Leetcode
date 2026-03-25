class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        n, m = len(word1), len(word2)
        
        # dp[i][j] = min operations to convert word1[0..i-1] -> word2[0..j-1]
        dp = [[0] * (m + 1) for _ in range(n + 1)]

        # Base cases
        for i in range(n + 1):
            dp[i][0] = i   # delete all chars
        for j in range(m + 1):
            dp[0][j] = j   # insert all chars

        # Fill DP table
        for i in range(1, n + 1):
            for j in range(1, m + 1):
                if word1[i - 1] == word2[j - 1]:
                    dp[i][j] = dp[i - 1][j - 1]
                else:
                    dp[i][j] = 1 + min(
                        dp[i - 1][j],    # delete
                        dp[i][j - 1],    # insert
                        dp[i - 1][j - 1] # replace
                    )

        return dp[n][m]

word1 = "abcdef"
word2 = "azced"
print(Solution().minDistance(word1, word2))  # Output: 3 (replace 'b'->'z', 'f'->'d', insert 'e')

# | Aspect               | Complexity        |
# | -------------------- | ----------------- |
# | **Time Complexity**  | O(n * m)          |
# | **Space Complexity** | O(n * m)          |
# Edit Distance Problem
#  dp edit distance dp
# algorithm dp bottom up tabulation
# approaches dynamic programming
#  technique dynamic programming
