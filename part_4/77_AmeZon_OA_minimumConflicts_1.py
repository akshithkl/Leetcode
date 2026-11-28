class Solution:
    def minimumConflicts(self, primary: str, secondary: str) -> int:

        primary
        secondary

        n = len(primary)
        m = len(secondary)

        dp = [[float("inf")] * (m + 1) for _ in range(n + 1)]
        dp[0][0] = 0

        # First column
        for i in range(n):
            c = primary[i]
            g = 0
            for u in range(i):
                if primary[u] > c:
                    g += 1
            dp[i + 1][0] = dp[i][0] + g

        # First row
        for j in range(m):
            c = secondary[j]
            conflict = 0
            for u in range(j):
                if secondary[u] > c:
                    conflict += 1
            dp[0][j + 1] = dp[0][j] + conflict

        # DP
        for i in range(n):
            for j in range(m):

                # Take next character from primary
                c = primary[i]
                conflict = 0                     
                for u in range(i):
                    if primary[u] > c:
                        conflict += 1
                for u in range(j + 1):
                    if secondary[u] > c:
                        conflict += 1

                dp[i + 1][j + 1] = min(
                    dp[i + 1][j + 1],
                    dp[i][j + 1] + conflict
                )

                # Take next character from secondary
                c = secondary[j]
                conflict = 0                     
                for u in range(i + 1):
                    if primary[u] > c:
                        conflict += 1
                for u in range(j):
                    if secondary[u] > c:
                        conflict += 1

                dp[i + 1][j + 1] = min(
                    dp[i + 1][j + 1],
                    dp[i + 1][j] + conflict
                )

        return dp[n][m]

# primary = "dae"
# secondary = "add"

primary = "za"
secondary = "d"

print(Solution().minimumConflicts(primary, secondary))


# | Aspect               | Value                                                         |
# | -------------------- | ------------------------------------------------------------- |
# | **Problem Type**     | Dynamic Programming (DP)                                      |
# | **Array Type**       | 2D DP Table                                                   |
# | **Algorithm**        | Dynamic Programming                                           |
# | **Approach**         | Bottom-Up DP                                                  |
# | **Technique**        | Prefix DP (Merge DP / Interleaving DP)                        |
# | **Time Complexity**  | **O((n + m) × (n + m))** (or **O(n² + m² + nm)**, equivalent) |
# | **Space Complexity** | **O(n × m)**                                                  |
