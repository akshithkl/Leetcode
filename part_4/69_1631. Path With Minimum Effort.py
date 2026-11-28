from heapq import heapify,heappop, heappush

class Solution:
    def minimumEffortPath(self, heights) -> int:
        rows = len(heights)
        cols = len(heights[0])

        heap = [(0, 0, 0)]      # effort, row, col

        effort = [[float('inf')] * cols for _ in range(rows)]
        effort[0][0] = 0

        directions = [(1,0), (-1,0), (0,1), (0,-1)]

        while heap:

            cur_effort, r, c = heappop(heap)

            if r == rows - 1 and c == cols - 1:
                return cur_effort

            for dr, dc in directions:

                nr = r + dr
                nc = c + dc

                if 0 <= nr < rows and 0 <= nc < cols:

                    diff = abs(heights[r][c] - heights[nr][nc])

                    new_effort = max(cur_effort, diff)

                    if new_effort < effort[nr][nc]:

                        effort[nr][nc] = new_effort
                        heappush(heap, (new_effort, nr, nc))
        


heights = [[1,2,2],[3,8,2],[5,3,5]]

# heights = [[1,10,6,7,8,9,2,1]]

sol = Solution()
print(sol.minimumEffortPath(heights))

# | Aspect               | Value                              |
# | -------------------- | ---------------------------------- |
# | **Problem Type**     | Graph                              |
# | **Array Type**       | 2D Matrix (Grid)                   |
# | **Algorithm**        | Dijkstra's Algorithm               |
# | **Approach**         | Shortest Path                      |
# | **Technique**        | Min Heap (Priority Queue) + Greedy |
# | **Time Complexity**  | O(m × n × log(m × n))              |
# | **Space Complexity** | O(m × n)                           |
