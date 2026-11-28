class Solution:
    def numIslands(self, grid) -> int:
        m = len(grid)
        n = len(grid[0])
        visit = set()

        def dfs(r,c):
            if r<0 or c<0 or r >= m or c >= n or grid[r][c]=="0" or (r,c) in visit:
                return True
            
            visit.add((r,c))

            dfs(r+1,c)
            dfs(r,c+1)
            dfs(r-1,c)
            dfs(r,c-1)

            return True

        count = 0
        for r in range(m):
            for c in range(n):
                if grid[r][c] == "1" and (r,c) not in visit and dfs(r,c):
                    count += 1
        
        return count


grid = [
    ['1', '1', '0', '0', '0'],
    ['1', '1', '0', '0', '0'],
    ['0', '0', '1', '0', '0'],
    ['0', '0', '0', '1', '1']
]

sol = Solution()

result = sol.numIslands(grid)
print(result)  # Output should be 3
