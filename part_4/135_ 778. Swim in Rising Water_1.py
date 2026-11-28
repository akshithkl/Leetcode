import heapq 
class Solution:
    def swimInWater(self, grid: list[list[int]]) -> int:
        n = len(grid)

        # Min heap: (water_level, row, col)
        heap = [(grid[0][0], 0, 0)]

        visited = set()

        directions = [(1, 0),(-1, 0),(0, 1),(0, -1)]

        while heap:

            water, row, col = heapq.heappop(heap)

            if (row, col) in visited:
                continue

            visited.add((row, col))

            # Destination reached
            if row == n - 1 and col == n - 1:
                return water

            # Explore 4 directions
            for dr, dc in directions:

                nr = row + dr
                nc = col + dc

                if 0 <= nr < n and 0 <= nc < n:

                    if (nr, nc) not in visited:

                        new_water = max(water, grid[nr][nc])

                        heapq.heappush(heap,(new_water, nr, nc))

        return -1


grid = [[0,1,2,3,4],[24,23,22,21,5],[12,13,14,15,16],[11,17,18,19,20],[10,9,8,7,6]]

# grid = [[0,2],[1,3]]

print(Solution().swimInWater(grid))


# | Aspect               | Value                                  |
# |----------------------|----------------------------------------|
# | Problem Type         | Graph / Path Finding                   |
# | Array Type           | 2D Matrix (Grid)                       |
# | Algorithm            | Dijkstra's Algorithm                    |
# | Approach             | Minimize Maximum Elevation Path         |
# | Technique            | Min Heap + Greedy + Visited Set         |
# | Time Complexity      | O(n² log n)                            |
# | Space Complexity     | O(n²)                                   |