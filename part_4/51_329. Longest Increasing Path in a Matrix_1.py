class Solution:
    def longestIncreasingPath(self, matrix):
        ROWS = len(matrix)
        COLS = len(matrix[0])

        dp = {}

        def dfs(r, c):

            if (r, c) in dp:
                return dp[(r, c)]

            res = 1

            directions = [
                (1, 0),
                (-1, 0),
                (0, 1),
                (0, -1)
            ]

            for dr, dc in directions:

                nr = r + dr
                nc = c + dc

                if (
                    0 <= nr < ROWS
                    and 0 <= nc < COLS
                    and matrix[nr][nc] > matrix[r][c]
                ):
                    res = max(res, 1 + dfs(nr, nc))

            dp[(r, c)] = res
            return res

        ans = 0

        for r in range(ROWS):
            for c in range(COLS):
                ans = max(ans, dfs(r, c))

        return ans

matrix = [
    [9, 9, 4],
    [6, 6, 8],
    [2, 1, 1]
]
solution = Solution()
print(solution.longestIncreasingPath(matrix))  # Output: 4 (the path is [1, 2, 6, 9])


# | Aspect               | Value                                  |
# | -------------------- | -------------------------------------- |
# | **Problem Type**     | Matrix Traversal / Longest Path        |
# | **Array Type**       | 2D Matrix                              |
# | **Algorithm**        | DFS + Memoization                      |
# | **Approach**         | Explore all increasing neighbors using DFS and cache results |
# | **Technique**        | Top-Down Dynamic Programming (DP)      |
# | **Time Complexity**  | O(m × n)                               |
# | **Space Complexity** | O(m × n)                               |