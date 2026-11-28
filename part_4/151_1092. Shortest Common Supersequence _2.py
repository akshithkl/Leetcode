
class Solution:
    def shortestCommonSupersequence(self, str1: str, str2: str) -> str:

        from functools import lru_cache

        m = len(str1)
        n = len(str2)

        # Step 1: Top-Down LCS using memoization
        @lru_cache(None)
        def dp(i, j):

            if i == 0 or j == 0:
                return 0

            if str1[i - 1] == str2[j - 1]:
                return 1 + dp(i - 1, j - 1)

            return max(
                dp(i - 1, j),
                dp(i, j - 1)
            )

        dp(m, n)

        # Step 2: Reconstruct SCS
        i = m
        j = n
        ans = []

        while i > 0 and j > 0:

            if str1[i - 1] == str2[j - 1]:
                ans.append(str1[i - 1])
                i -= 1
                j -= 1

            elif dp(i - 1, j) > dp(i, j - 1):
                ans.append(str1[i - 1])
                i -= 1

            else:
                ans.append(str2[j - 1])
                j -= 1

        # Step 3: Remaining characters
        while i > 0:
            ans.append(str1[i - 1])
            i -= 1

        while j > 0:
            ans.append(str2[j - 1])
            j -= 1

        # Step 4: Reverse
        return "".join(ans[::-1])


str1 = "abac"
str2 = "cab"

print(Solution().shortestCommonSupersequence(str1, str2))



str1 = "abac"
str2 = "cab"
print(Solution().shortestCommonSupersequence(str1, str2))

# | Aspect               | Value                                      |
# |----------------------|--------------------------------------------|
# | Problem Type         | Dynamic Programming (DP)                    |
# | Array Type           | 2D DP Memoization / Matrix                 |
# | Algorithm            | Longest Common Subsequence (LCS)             |
# | Approach             | Top-Down DP (Recursion + Memoization)       |
# | Technique            | DP State Transition + Backtracking          |
# | Time Complexity      | O(m * n)                                   |
# | Space Complexity     | O(m * n)                                   |
#```

