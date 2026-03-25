class Solution:
    def minFallingPathSum(self, matrix):
        n = len(matrix)
        memo = {}

        def dfs(r, c):
            if c < 0 or c >= n:
                return float('inf')
            if r == n - 1:
                return matrix[r][c]

            if (r, c) in memo:
                return memo[(r, c)]

            down_left = dfs(r + 1, c - 1)
            down = dfs(r + 1, c)
            down_right = dfs(r + 1, c + 1)

            memo[(r, c)] = matrix[r][c] + min(down_left, down, down_right)
            return memo[(r, c)]


        best = float('inf')
        for c in range(n):
            best = min(best, dfs(0, c))
        return best


# Example usage:
matrix = [[2,1,3],[6,5,4],[7,8,9]]
print(Solution().minFallingPathSum(matrix))  # Output: 13

# | Aspect               | Value                     |
# | -------------------- | ------------------------- |
# | **Algorithm**        | Dynamic Programming       |
# | **Technique**        | Top-Down (Memoization)    |
# | **Time Complexity**  | `O(n^2)`                  |
# | **Space Complexity** | `O(n^2)` (memo + stack)   |
# | **Problem Type**     | DP on Grids               |