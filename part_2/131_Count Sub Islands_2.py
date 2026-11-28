from collections import deque

class Solution:
    def countSubIslands(self, grid1, grid2):

        rows = len(grid1)
        cols = len(grid1[0])

        directions = [(1,0), (-1,0), (0,1), (0,-1)]

        count = 0

        for r in range(rows):
            for c in range(cols):

                # Start BFS on every island in grid2
                if grid2[r][c] == 1:

                    queue = deque()
                    queue.append((r, c))

                    grid2[r][c] = 0

                    is_sub = True

                    while queue:

                        x, y = queue.popleft()

                        # If grid1 has water here
                        if grid1[x][y] == 0:
                            is_sub = False

                        for dx, dy in directions:

                            nx = x + dx
                            ny = y + dy

                            if (0 <= nx < rows and
                                0 <= ny < cols and
                                grid2[nx][ny] == 1):

                                queue.append((nx, ny))
                                grid2[nx][ny] = 0

                    if is_sub:
                        count += 1

        return count


grid1 = [[1,1,1,0,0],[0,1,1,1,1],[0,0,0,0,0],[1,0,0,0,0],[1,1,0,1,1]]
grid2 = [[1,1,1,0,0],[0,0,1,1,1],[0,1,0,0,0],[1,0,1,1,0],[0,1,0,1,0]]
print(Solution().countSubIslands(grid1, grid2))

# | **Aspect**             | **Details**                                                            |
# | ---------------------- | ---------------------------------------------------------------------- |
# | **Algorithm**          | Breadth-First Search (BFS)                                                                                 
# | **Approach/Technique** | Graph Traversal on a Grid (Flood Fill)                                                                     
# | **Time Complexity**    | **O(R × C)** – each cell is visited at most once                                                            
# | **Space Complexity**   | **O(R × C)** – due to queue + visited cells (worst case all land)                                           
# | **Key Idea**           | Traverse every island in `grid2` using BFS, check if
#  all its land cells exist in `grid1`
#  If yes, count as sub-island |

