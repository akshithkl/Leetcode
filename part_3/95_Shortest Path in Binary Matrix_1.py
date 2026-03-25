from collections import deque


class Solution:
    def shortestPathBinaryMatrix(self, grid) -> int:
        n = len(grid)
        
        # If start or end is blocked
        if grid[0][0] == 1 or grid[n-1][n-1] == 1:
            return -1
        
        q = deque([(0, 0, 1)])
        visit = {(0, 0)}
        
        directions = [
            (0, 1), (1, 0), (1, 1),
            (-1, -1), (-1, 0), (0, -1),
            (-1, 1), (1, -1)
        ]
        
        while q:
            r, c, length = q.popleft()
            
            if r == n - 1 and c == n - 1:
                return length
            
            for dr, dc in directions:
                nr, nc = r + dr, c + dc
                
                if (0 <= nr < n and 
                    0 <= nc < n and 
                    grid[nr][nc] == 0 and 
                    (nr, nc) not in visit):
                    
                    q.append((nr, nc, length + 1))
                    visit.add((nr, nc))
        
        return -1


# grid = [[0,0,0],[1,1,0],[1,1,0]]
grid = [[0,0,0],[0,0,0],[0,0,0]]
sol = Solution()
print(sol.shortestPathBinaryMatrix(grid))



# | **Aspect**            | **Value**                                                                 |
# | --------------------- | ------------------------------------------------------------------------- |
# | **Algorithm**         | Breadth-First Search (BFS)                                                |
# | **Approach**          | Level-order traversal in 8 directions from top-left to bottom-right     |
# | **Technique**         | Queue + Visited Set + Grid Boundary Checking                             |
# | **Time Complexity**   | `O(n^2)` (each cell in the n x n grid is visited at most once)          |
# | **Space Complexity**  | `O(n^2)` (for the queue and visited set in worst case)                  |
