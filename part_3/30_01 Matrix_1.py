class Solution:
    def updateMatrix(self, mat):

        rows, cols = len(mat), len(mat[0])
        dist = [[float('inf')] * cols for _ in range(rows)]

        for r in range(rows):
            for c in range(cols):
                if mat[r][c] == 0:
                    dist[r][c] = 0
                else:
                    if r > 0:
                        dist[r][c] = min(dist[r][c], dist[r-1][c] + 1)
                    if c > 0:
                        dist[r][c] = min(dist[r][c], dist[r][c-1] + 1)

        for r in range(rows-1, -1, -1):
            for c in range(cols-1, -1, -1):
                if r < rows - 1:
                    dist[r][c] = min(dist[r][c], dist[r+1][c] + 1)
                if c < cols - 1:
                    dist[r][c] = min(dist[r][c], dist[r][c+1] + 1)

        return dist

# mat = [[0,0,0],[0,1,0],[0,0,0]]
mat = [[1, 0, 1, 1, 1, 1, 1],
       [1, 1, 1, 1, 1, 1, 0],
       [1, 1, 1, 0, 1, 1, 1],
       [1, 1, 1, 1, 1, 1, 1]]

sol = Solution()
print(sol.updateMatrix(mat))  # Output: [[0,0,0],[0,1,0],[0,0,0]]

# | Part                    | Description                                      |
# | ----------------------- | ------------------------------------------------ |
# | **Algorithm**           | Dynamic Programming                              |
# | **Technique**           | Two-Pass Matrix Traversal                        |
# | **Data Structure Used** | 2D List for Distance Storage                     |
# | **Time Complexity**     |  O(m * n)                                        |
# | **Space Complexity**    |  O(m * n)                                        |

# DP matrix two pass