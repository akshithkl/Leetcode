
class Solution:
    def shortestCommonSupersequence(self, str1: str, str2: str) -> str:

        m = len(str1)
        n = len(str2)

        # Step 1: Bottom-Up LCS DP
        dp = [[0] * (n + 1) for _ in range(m + 1)]

        for i in range(1, m + 1):
            for j in range(1, n + 1):

                if str1[i - 1] == str2[j - 1]:
                    dp[i][j] = 1 + dp[i - 1][j - 1]

                else:
                    dp[i][j] = max(
                        dp[i - 1][j],
                        dp[i][j - 1]
                    )

        # Step 2: Construct SCS using DP table
        i = m
        j = n
        ans = []

        while i > 0 and j > 0:

            if str1[i - 1] == str2[j - 1]:
                ans.append(str1[i - 1])
                i -= 1
                j -= 1

            elif dp[i - 1][j] > dp[i][j - 1]:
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

        # Step 4: Reverse and return
        return "".join(ans[::-1])

str1 = "abac"
str2 = "cab"
print(Solution().shortestCommonSupersequence(str1, str2))


# | Aspect               | Value                                      |
# |----------------------|--------------------------------------------|
# | Problem Type         | Dynamic Programming (DP)                    |
# | Array Type           | 2D DP Table / Matrix                       |
# | Algorithm             | Longest Common Subsequence (LCS)             |
# | Approach              | Bottom-Up DP (Tabulation) + Reconstruction |
# | Technique             | DP State Transition + Backtracking          |
# | Time Complexity       | O(m * n)                                   |
# | Space Complexity      | O(m * n)                                   |
#```