class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        memo = {}  # key = (i, j), value = LCS length from text1[i:] and text2[j:]

        def lcs(i, j):
            if i == len(text1) or j == len(text2):
                return 0

            if (i, j) in memo:
                return memo[(i, j)]

            if text1[i] == text2[j]:
                memo[(i, j)] = 1 + lcs(i + 1, j + 1)
            else:
                memo[(i, j)] = max(lcs(i + 1, j),
                                    lcs(i, j + 1))


            return memo[(i, j)]

        return lcs(0, 0)

# Example usage:
text1 = "abcde"
text2 = "ace"
print(Solution().longestCommonSubsequence(text1, text2))  # Output: 3


# | Aspect               | Value                     |
# | -------------------- | ------------------------- |
# | **Algorithm**        | Dynamic Programming       |
# | **Technique**        | Top-Down (Memoization)    |
# | **Time Complexity**  | `O(m * n)`                |
# | **Space Complexity** | `O(m * n)` (memo + stack) |
# | **Problem Type**     | DP on Strings             |
