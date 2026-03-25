class Solution:
    def numDistinct(self, s: str, t: str) -> int:
        m, n = len(s), len(t)

        # dp[i][j] = number of ways to form t[0..j-1] using s[0..i-1]
        dp = [[0] * (n + 1) for _ in range(m + 1)]

        # Base case: t is empty (only one way to form empty string)
        for i in range(m + 1):
            dp[i][0] = 1                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              

        # Fill the DP table
        for i in range(1, m + 1):
            for j in range(1, n + 1):
                if s[i - 1] == t[j - 1]:
                    # Take s[i-1] or skip it
                    dp[i][j] = dp[i - 1][j - 1] + dp[i - 1][j]
                else:
                    # Only skip s[i-1]
                    dp[i][j] = dp[i - 1][j]

        return dp[m][n]

s = "babgbag"
t = "bag"

sol = Solution()
print("Number of distinct subsequences:", sol.numDistinct(s, t))  # Output: 5



# | Aspect               | Value                           |
# | -------------------- | ------------------------------- |
# | **Algorithm Type**   | Dynamic Programming (Bottom-Up) |
# | **Approach**         | Iterative Table Filling         |
# | **Time Complexity**  | O(m × n)                        |
# | **Space Complexity** | O(m × n)                        |
# | **Use Case**         | Count subsequences              |
