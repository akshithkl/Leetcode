from collections import deque

class Solution:
    def updateMatrix(self, mat):
        rows, cols = len(mat), len(mat[0])
        q = deque()

        # Step 1: Add all 0s to queue, mark 1s as -1 (unvisited)
        for r in range(rows):
            for c in range(cols):
                if mat[r][c] == 0:
                    q.append((r, c))
                else:
                    mat[r][c] = -1  # unvisited

        # Step 2: BFS in 4 directions
        directions = [(1,0), (-1,0), (0,1), (0,-1)]
        while q:
            r, c = q.popleft()
            for dr, dc in directions:
                nr, nc = r + dr, c + dc
                if 0 <= nr < rows and 0 <= nc < cols and mat[nr][nc] == -1:
                    mat[nr][nc] = mat[r][c] + 1
                    q.append((nr, nc))

        return mat

mat = [[1, 0, 1, 1, 1, 1, 1],
       [1, 1, 1, 1, 1, 1, 0],
       [1, 1, 1, 0, 1, 1, 1],
       [1, 1, 1, 1, 1, 1, 1]]

sol = Solution()
print(sol.updateMatrix(mat))  # Output: [[1,0,1,2,3,4,5],[2,1,2,3,4,3,0],[3,2,1,0,1,2,1],[4,3,2,1,2,3,2]]

# | Part                    | Description                                      |
# | ----------------------- | ------------------------------------------------ |
# | **Algorithm**           | Breadth-First Search (BFS)                       |
# | **Technique**           | Multi-Source BFS                                 |
# | **Data Structure Used** | Queue (Deque) for BFS                            |
# | **Time Complexity**     |  O(m * n)                                        |
# | **Space Complexity**    |  O(m * n)                                        |

# BFS multi-source
