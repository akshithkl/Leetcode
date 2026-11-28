class Solution:
    def longestIncreasingPath(self, matrix) -> int:
        m = len(matrix)
        n = len(matrix[0])
        
        def dfs(r,c,prev):
            if r < 0 or c < 0 or r >= m or c >= n or prev >= matrix[r][c] :
                return 0
            

            down = dfs(r+1,c,matrix[r][c])
            right = dfs(r,c+1,matrix[r][c])
            up = dfs(r-1,c,matrix[r][c])
            left =dfs(r,c-1,matrix[r][c])

            return 1 + max(down,right,up,left)

        ans = 0
        for i in range(m):
            for j in range(n):
                ans = max(ans, dfs(i,j,-1))
        return ans

# Example usage
matrix = [
    [9, 9, 4],
    [6, 6, 8],
    [2, 1, 1]
]
solution = Solution()
print(solution.longestIncreasingPath(matrix))  # Output: 4 (the path is [1, 2, 6, 9])