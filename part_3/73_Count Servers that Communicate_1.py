class Solution:
    def countServers(self, grid):
        rows = len(grid)
        cols = len(grid[0]) if rows > 0 else 0

        rowCount = [0] * rows
        colCount = [0] * cols

        servers = 0

        # First pass: count servers in each row and column
        for row in range(rows):
            for col in range(cols):
                if grid[row][col] == 1:
                    rowCount[row] += 1
                    colCount[col] += 1

        # Second pass: count communicating servers
        for row in range(rows):
            for col in range(cols):
                if grid[row][col] == 1 and (rowCount[row] > 1 or colCount[col] > 1):
                    servers += 1

        return servers
    
grid = [[1,1,0,0],[0,0,1,0],[0,0,1,0],[0,0,0,1]]
sol = Solution()
print(sol.countServers(grid))

# | Aspect           | Answer                            |
# | ---------------- | --------------------------------- |
# | Problem Type     | Matrix / Grid                     |
# | Algorithm        | Row–Column Counting               |
# | Technique        | **Frequency Counting**            |
# | Data Structure   | Lists (Arrays)                    |
# | Traversal        | 2D Grid Traversal (**Two Pass**)  |
# | Time Complexity  | **O(rows × cols)**                |
# | Space Complexity | **O(rows + cols)**                |
# | Input Type       | 2D Integer Matrix                 |
# | Condition Used   | Same Row **OR** Same Column       |
# | Optimization     | Avoids Re-scanning Rows & Columns |
# | Edge Case Handle | Empty Grid Check (`rows > 0`)     |
# | LeetCode Level   | Medium                            |
