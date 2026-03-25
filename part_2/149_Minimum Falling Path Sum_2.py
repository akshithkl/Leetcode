class Solution:
    def minFallingPathSum(self, matrix):
        n = len(matrix)

        for r in range(n - 2, -1, -1):
            for c in range(n):

                best_next = matrix[r + 1][c]
                if c > 0:
                    best_next = min(best_next, matrix[r + 1][c - 1])
                if c < n - 1:
                    best_next = min(best_next, matrix[r + 1][c + 1])
                
                matrix[r][c] += best_next  

        return min(matrix[0])

matrix = [[2,1,3],[6,5,4],[7,8,9]]
print(Solution().minFallingPathSum(matrix))  # Output: 13

# | Aspect               | Value                     |
# | -------------------- | ------------------------- |
# | **Algorithm**        | Dynamic Programming       |
# | **Technique**        | Bottom-Up (Tabulation)    |
# | **Time Complexity**  | `O(n^2)`                  |
# | **Space Complexity** | `O(1)` (in-place update)   |
# | **Problem Type**     | DP on Grids               |
