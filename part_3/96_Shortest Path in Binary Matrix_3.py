class Solution:
    def shortestPathBinaryMatrix(self, grid):
        n = len(grid)

        if grid[0][0] == 1 or grid[n - 1][n - 1] == 1:
            return -1

        self.ans = float("inf")
        visit = set()

        def dfs(r, c, length):

            if r < 0 or r >= n or c < 0 or c >= n:
                return

            if grid[r][c] == 1 or (r, c) in visit:
                return

            if r == n - 1 and c == n - 1:
                self.ans = min(self.ans, length)
                return

            visit.add((r, c))

            # Right
            dfs(r, c + 1, length + 1)

            # Down
            dfs(r + 1, c, length + 1)

            # Down-Right
            dfs(r + 1, c + 1, length + 1)

            # Up-Left
            dfs(r - 1, c - 1, length + 1)

            # Up
            dfs(r - 1, c, length + 1)

            # Left
            dfs(r, c - 1, length + 1)

            # Up-Right
            dfs(r - 1, c + 1, length + 1)

            # Down-Left
            dfs(r + 1, c - 1, length + 1)

            visit.remove((r, c))  # Backtrack

        dfs(0, 0, 1)

        return self.ans if self.ans != float("inf") else -1


# grid = [
#     [0, 0, 0],
#     [0, 0, 0],
#     [0, 0, 0]
# ]
grid = [
    [0, 0, 0],
    [1, 1, 0],
    [1, 1, 0]
]

sol = Solution()
print(sol.shortestPathBinaryMatrix(grid))