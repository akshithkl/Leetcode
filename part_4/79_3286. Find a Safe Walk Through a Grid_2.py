class Solution:
    def findSafeWalk(self, grid, health: int) -> bool:
        visit = set()
        m = len(grid)
        n = len(grid[0])

        def dfs(r, c, health):
            if r < 0 or r >= m or c < 0 or c >= n:
                return False

            if (r, c) in visit:
                return False

            health -= grid[r][c]

            if health <= 0:
                return False

            if r == m - 1 and c == n - 1:
                return True

            visit.add((r, c))

            ans = (
                dfs(r + 1, c, health) or
                dfs(r - 1, c, health) or
                dfs(r, c + 1, health) or
                dfs(r, c - 1, health)
            )

            visit.remove((r, c))

            return ans
        
        return dfs(0,0,health)

grid = [[0,1,0,0,0],[0,1,0,1,0],[0,0,0,1,0]]
health = 1
sol = Solution()
print(sol.findSafeWalk(grid, health))