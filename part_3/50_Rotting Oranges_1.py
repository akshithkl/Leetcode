from collections import deque

class Solution:
    def orangesRotting(self, grid):
        rows, cols = len(grid), len(grid[0])
        queue = deque()
        fresh = 0

        # Step 1: Count fresh oranges & push initial rotten ones into queue
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 2:
                    queue.append((r, c, 0))  # store position + time
                elif grid[r][c] == 1:
                    fresh += 1

        # If no fresh oranges → 0 minutes
        if fresh == 0:
            return 0

        directions = [(1,0), (-1,0), (0,1), (0,-1)]
        minutes = 0

        # Step 2: BFS to rot neighbors
        while queue:
            r, c, time = queue.popleft()
            minutes = max(minutes, time)            
            
            for dr, dc in directions:
                nr, nc = r + dr, c + dc
                if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 1:
                    grid[nr][nc] = 2   # rot it
                    fresh -= 1
                    queue.append((nr, nc, time + 1))
                          

        # Step 3: If fresh remains → impossible
        return minutes if fresh == 0 else -1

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
