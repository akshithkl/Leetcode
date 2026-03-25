class Solution(object):
    def uniquePaths(self, m, n):
        memo = {}

        def dfs(i, j):
            # If we reach bottom-right cell
            if i == m - 1 and j == n - 1:
                return 1
            # If out of bounds
            if i >= m or j >= n:
                return 0
            # If already computed
            if (i, j) in memo:
                return memo[(i, j)]

            # Move down or right
            memo[(i, j)] = dfs(i + 1, j) + dfs(i, j + 1)
            return memo[(i, j)]

        return dfs(0, 0)


# Example
sol = Solution()
print(sol.uniquePaths(3, 7))  # Output: 28
