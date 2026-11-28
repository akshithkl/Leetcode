class Solution:
    def orangesRotting(self, grid):
        rows, cols = len(grid), len(grid[0])

        # Store the earliest time each orange rots
        time = [[float('inf')] * cols for _ in range(rows)]

        def dfs(r, c, t):
            # Out of bounds
            if r < 0 or r >= rows or c < 0 or c >= cols:
                return

            # Empty cell
            if grid[r][c] == 0:
                return

            # Already reached faster
            if t >= time[r][c]:
                return

            time[r][c] = t

            dfs(r + 1, c, t + 1)
            dfs(r - 1, c, t + 1)
            dfs(r, c + 1, t + 1)
            dfs(r, c - 1, t + 1)

        # Start DFS from every rotten orange
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 2:
                    dfs(r, c, 0)

        ans = 0

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1:
                    if time[r][c] == float('inf'):
                        return -1
                    ans = max(ans, time[r][c])

        return ans

# grid = [[2,1,1],[1,1,0],[0,1,1]]
grid = [[1,2,1,0,0,1],[1,1,0,0,0,1],[0,1,1,0,0,1],[0,1,1,1,1,1],[0,0,0,1,0,1],[0,0,0,2,1,1]]
print(Solution().orangesRotting(grid))

# | **Aspect**            | **Value**                                                                |
# | --------------------- | ------------------------------------------------------------------------ |
# | **Algorithm**         | Depth-First Search (DFS)                                              |
# | **Approach**          | Multi-Source DFS                                                        |
# | **Technique**         | Recursive DFS with Time Tracking                                         |
# | **Time Complexity**   | `O(m * n)` (where m and n are grid dimensions)                          |
# | **Space Complexity**  | `O(m * n)` (in worst case, all oranges are rotten)                      |
