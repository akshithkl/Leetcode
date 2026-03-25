class Solution:
    def minFallingPathSum(self, matrix):
        n = len(matrix)

        def dfs(r, c):
            # If column out of bounds, path invalid → infinity
            if c < 0 or c >= n:
                return float('inf')
            
            # Base case: last row → just return that cell
            if r == n - 1:
                return matrix[r][c]
            
            # Try all 3 possible moves: down-left, down, down-right
            down_left = dfs(r + 1, c - 1)
            down = dfs(r + 1, c)
            down_right = dfs(r + 1, c + 1)

            # Current value + best of next row
            return matrix[r][c] + min(down_left, down, down_right)

        # Try starting from every column in first row
        result = float('inf')
        for c in range(n):
            result = min(result, dfs(0, c))
        return result

# Example usage:
matrix = [[2,1,3],[6,5,4],[7,8,9]]
print(Solution().minFallingPathSum(matrix))  # Output: 13

# | Technique Used                  | Time Complexity | Space Complexity |
# | ------------------------------- | --------------- | ---------------- |
# | DFS (Brute Force, Backtracking) | (O(3^n))        | (O(n))           |
