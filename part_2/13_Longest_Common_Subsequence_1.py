class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        dp = [[0 for j in range(len(text2) + 1)] for i in range(len(text1) + 1)]
        
        for i in range(len(text1) - 1, -1, -1):
            for j in range(len(text2) - 1, -1, -1):
                if text1[i] == text2[j]:
                    dp[i][j] =  1 + dp[i + 1][j + 1]
                else:
                    dp[i][j] = max(dp[i][j + 1], dp[i + 1][j])

        return dp[0][0]

text1 = "abcde"
text2 = "ace"

# text1 = "ezupkr"
# text2 = "ubmrapg"
print(Solution().longestCommonSubsequence(text1, text2))


# | Aspect             | Value                               |
# | ------------------ | ----------------------------------- |
# | Algorithm          | Dynamic Programming                 |
# | Technique          | Bottom-Up Tabulation                |
# | Time Complexity    | `O(m * n)`                          |
# | Space Complexity   | `O(m * n)`                          |
# | Problem Type       | DP on Strings                       |
# | Optimizable Space? | Yes, to `O(n)` using rolling arrays |
