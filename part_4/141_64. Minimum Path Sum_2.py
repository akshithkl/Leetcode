class Solution:
    def minPathSum(self, grid) -> int:
        m = len(grid)
        n = len(grid[0])

        memo = {}
        def dfs(i, j):

            if i >= m or j >= n:
                return float('inf')

            if i == m - 1 and j == n - 1:
                return grid[i][j]
            
            if (i, j) in memo:
                return memo[(i, j)]


            right = dfs(i, j + 1)
            down = dfs(i + 1, j)

            memo[(i, j)] = grid[i][j] + min(right, down)
            return memo[(i, j)]

        return dfs(0, 0)


grid = [[1, 3, 1], [1, 5, 1], [4, 2, 1]]
print(Solution().minPathSum(grid))