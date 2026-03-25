class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        def lcs(i, j):
            if i == len(text1) or j == len(text2):
                return 0
            if text1[i] == text2[j]:
                return 1 + lcs(i + 1, j + 1)
            else:
                return max(lcs(i + 1, j), lcs(i, j + 1))

        return lcs(0, 0)
text1 = "abcde"
text2 = "ace"
print(Solution().longestCommonSubsequence(text1, text2))


# | Aspect               | Value                                                   |
# | -------------------- | ------------------------------------------------------- |
# | **Algorithm**        | Recursion (Brute-Force)                                 |
# | **Technique**        | Exhaustive Search                                       |
# | **Time Complexity**  | `O(2^(m + n))`                                          |
# | **Space Complexity** | `O(m + n)` (recursion stack depth)                      |
# | **Problem Type**     | Combinatorial, Recursive Substructure                   |
# | **Optimizable?**     | Yes → Memoization / Dynamic Programming                 |
# | **When to Use?**     | Educational purposes, base case to understand recursion |
