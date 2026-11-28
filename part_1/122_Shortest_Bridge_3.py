from collections import deque
class Solution:
    def shortestBridge(self, grid: list[list[int]]) -> int:
        direction = [(0,1), (1,0), (0,-1), (-1,0)]
        n = len(grid)
        q1 = deque()

        for i in range(n):
            for j in range(n):
                if grid[i][j] == 1:
                    q1.append((i, j))
                    grid[i][j] = 2
                
                    break
            break
        
        q2 = deque()
        while q1:
            r, c = q1.popleft()
            q2.append((r, c))

            for dr, dc in direction:
                nr = dr + r
                nc = dc + c
            
                if 0 <= nr < n and 0 <= nc < n:
                    if grid[nr][nc] == 1:
                        q1.append((nr, nc))
                        q2.append((nr, nc))
                        grid[nr][nc] = 2
        
        distance = 0
        while q2:
            for _ in range(len(q2)):
                r, c = q2.popleft()

                for dr, dc in direction:
                    nr = dr + r
                    nc = dc + c

                    if 0 <= nr < n and 0 <= nc < n:

                        if grid[nr][nc] == 2:
                            continue
                        
                        if grid[nr][nc] == 1:
                            return distance
                        
                        if grid[nr][nc] == 0:
                            q2.append((nr, nc))
                
            distance += 1
        return distance
# grid = [[1,1,1,1,1],[1,0,0,0,1],[1,0,1,0,1],[1,0,0,0,1],[1,1,1,1,1]]
grid =  [[0,1,0],[0,0,0],[0,0,1]]
print(Solution().shortestBridge(grid))
