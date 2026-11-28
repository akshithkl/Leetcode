class Solution:
    def maxAreaOfIsland(self, grid) -> int:
        m = len(grid)
        n = len(grid[0])
        visit = set()

        def dfs(r,c):
            if r < 0 or c < 0 or r >= m or c >= n or grid[r][c] == 0 or (r,c) in visit:
                return 0
            
            visit.add((r,c))

            down = dfs(r+1,c)
            right = dfs(r,c+1)
            up = dfs(r-1,c)
            left = dfs(r,c-1)

            return 1 + (down + left + right+ up)
        
        ans = 0
        for r in range(m):
            for c in range(n):
                if (r,c) not in visit and grid[r][c] == 1:
                    ans = max(ans, dfs(r,c))
        
        return ans

grid = [[0,0,1,0,0,0,0,1,0,0,0,0,0],
        [0,0,0,0,0,0,0,1,1,1,0,0,0],
        [0,1,1,0,1,0,0,0,0,0,0,0,0],
        [0,1,0,0,1,1,0,0,1,0,1,0,0],
        [0,1,0,0,1,1,0,0,1,1,1,0,0],
        [0,0,0,0,0,0,0,0,0 ,0,1,0,0],
        [0,0,0,0,0,0,0,1,1,1,0,0,0],
        [0,0,0,0,0,0,0,1,1,0,0,0,0],
        [0,0,0,0,0,0,0,0,0,0,0,0,0]]

solution = Solution()
print(solution.maxAreaOfIsland(grid))  # Output: 6