class Solution:
    def orangesRotting(self, grid) -> int:
        visit = set()
        q = []
        m = len(grid)
        n = len(grid[0])
        direction = [(0,1),(1,0),(0,-1),(-1,0)]

        for i in range(m):
            for j in range(n):
                if grid[i][j] == 2:
                    q.append((i,j,0))
                    visit.add((i,j))
  
        res = 0
        while q:
            r, c, L = q.pop(0)
            res = max(res, L)


            for dr, dc in direction:
                nr = r + dr
                nc = c + dc

                if nr < m and 0 <= nr and nc < n and 0 <= nc and (nr,nc) not in visit:
                    if grid[nr][nc] == 1:
                        visit.add((nr,nc))
                        grid[nr][nc] = 2
                        q.append((nr,nc, L+1))
        
        for i in range(m):
            for j in range(n):
                if grid[i][j] == 1:
                    return -1
        return res


# grid = [[2,1,1],[1,1,0],[0,1,1]]
grid = [[1,2,1,0,0,1],[1,1,0,0,0,1],[0,1,1,0,0,1],[0,1,1,1,1,1],[0,0,0,1,0,1],[0,0,0,2,1,1]]
print(Solution().orangesRotting(grid))

# | **Aspect**            | **Value**                                                                |
# | --------------------- | ------------------------------------------------------------------------ |
# | **Algorithm**         | Breadth-First Search (BFS)                                              |
# | **Approach**          | Multi-Source BFS                                                        |
# | **Technique**         | Queue for Level-Order Traversal                                         |
# | **Time Complexity**   | `O(m * n)` (where m and n are grid dimensions)                          |
# | **Space Complexity**  | `O(m * n)` (in worst case, all oranges are rotten)                      |
