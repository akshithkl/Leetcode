
from collections import deque

class Solution:
    def shortestBridge(self, grid):
        n = len(grid)
        q = deque()

        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]

        # Step 1: Find the first island using DFS
        def dfs(r, c):
            if r < 0 or r >= n or c < 0 or c >= n:
                return

            if grid[r][c] != 1:
                return

            grid[r][c] = 2
            q.append((r, c))

            for dr, dc in directions:
                dfs(r + dr, c + dc)

        # Find any cell belonging to the first island
        found = False

        for r in range(n):
            for c in range(n):
                if grid[r][c] == 1:
                    dfs(r, c)
                    found = True
                    break
            if found:
                break

        # Step 2: BFS from all cells of the first island
        distance = 0

        while q:
            for _ in range(len(q)):
                r, c = q.popleft()

                for dr, dc in directions:
                    nr = r + dr
                    nc = c + dc

                    if nr < 0 or nr >= n or nc < 0 or nc >= n:
                        continue

                    if grid[nr][nc] == 2:
                        continue

                    if grid[nr][nc] == 1:
                        return distance

                    grid[nr][nc] = 2
                    q.append((nr, nc))

            distance += 1

        return -1



# grid = [[0,1],[1,0]]
# grid = [[1,1,1,1,1],[1,0,0,0,1],[1,0,1,0,1],[1,0,0,0,1],[1,1,1,1,1]]
grid =  [[0,1,0],[0,0,0],[0,0,1]]
print(Solution().shortestBridge(grid))



# output




# | **Aspect**              | **Details**                                                               |
# | ----------------------- | ------------------------------------------------------------------------- |
# | **Problem Type**        | Graph traversal                                                           |
# | **Input**               | `n x n` binary grid (0: water, 1: land)                                   |
# | **Goal**                | Find minimum number of `0`s to flip to connect two islands                |
# | **Algorithm**           | - DFS (for island marking) <br> - BFS (for shortest path search)          |
# | **Approach**            | - Flood fill with DFS <br> - Multi-source BFS                             |
# | **Techniques Used**     | - DFS recursion <br> - Manual BFS queue (list) <br> - Visited matrix      |
# | **Time Complexity**     | `O(N^2)`                                                                  |
# | **Space Complexity**    | `O(N^2)`                                                                  |
# | **Why Time is O(N²)?**  | Every cell is visited at most once during DFS and once during BFS         |
# | **Why Space is O(N²)?** | - `visited` matrix: O(N²) <br> - BFS queue: O(N²) <br> - DFS stack: O(N²) |
# | **Output**              | Minimum number of `0`s to flip (integer)                                  |
# | **Edge Cases Handled**  | Assumes exactly 2 islands (guaranteed by problem constraints)             |

