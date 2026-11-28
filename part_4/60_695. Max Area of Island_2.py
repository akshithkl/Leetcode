from collections import deque

class Solution:
    def maxAreaOfIsland(self, grid):
        rows, cols = len(grid), len(grid[0])
        visit = set()
        maxArea = 0

        for r in range(rows):
            for c in range(cols):

                if grid[r][c] == 1 and (r, c) not in visit:

                    q = deque([(r, c)])
                    visit.add((r, c))
                    area = 0

                    while q:
                        row, col = q.popleft()
                        area += 1

                        directions = [
                            (1, 0),
                            (-1, 0),
                            (0, 1),
                            (0, -1)
                        ]

                        for dr, dc in directions:
                            nr, nc = row + dr, col + dc

                            if (
                                0 <= nr < rows and
                                0 <= nc < cols and
                                grid[nr][nc] == 1 and
                                (nr, nc) not in visit
                            ):
                                visit.add((nr, nc))
                                q.append((nr, nc))

                    maxArea = max(maxArea, area)

        return maxArea

grid = [[0,1,1,0],
        [0,1,1,0],
        [0,0,0,0],
        [0,1,1,0]]
solution = Solution()
print(solution.maxAreaOfIsland(grid))  

# grid = [[0,0,1,0,0,0,0,1,0,0,0,0,0],
#         [0,0,0,0,0,0,0,1,1,1,0,0,0],
#         [0,1,1,0,1,0,0,0,0,0,0,0,0],
#         [0,1,0,0,1,1,0,0,1,0,1,0,0],
#         [0,1,0,0,1,1,0,0,1,1,1,0,0],
#         [0,0,0,0,0,0,0,0,0 ,0,1,0,0],
#         [0,0,0,0,0,0,0,1,1,1,0,0,0],
#         [0,0,0,0,0,0,0,1,1,0,0,0,0],
#         [0,0,0,0,0,0,0,0,0,0,0,0,0]]

# solution = Solution()
# print(solution.maxAreaOfIsland(grid))  # Output: 6