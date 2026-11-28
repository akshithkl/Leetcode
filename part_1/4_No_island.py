def num_islands(grid):
    if len(grid) == 0:
        return 0

    def mark_island(grid, i, j, m, n):
        if i < 0 or j < 0 or i >= m or j >= n or grid[i][j] != '1':
            return
        grid[i][j] = '2'  # Mark the cell as visited
        # Recursively mark the connected land
        mark_island(grid, i, j + 1, m, n)  # right
        mark_island(grid, i, j - 1, m, n)  # left
        mark_island(grid, i + 1, j, m, n)  # down
        mark_island(grid, i - 1, j, m, n)  # up
    

    count = 0
    rows, cols = len(grid), len(grid[0])

    for i in range(rows):
        for j in range(cols):
            if grid[i][j] == '1':
                mark_island(grid, i, j, rows, cols)
                count += 1

    return count


# Example usage
grid = [
    ['1', '1', '0', '0', '0'],
    ['1', '1', '0', '0', '0'],
    ['0', '0', '1', '0', '0'],
    ['0', '0', '0', '1', '1']
]

result = num_islands(grid)
print(result)  # Output should be 3


# | Aspect               | Value                                         |
# | -------------------- | --------------------------------------------- |
# | **Problem Type**     | Graph Traversal Problem                       |
# | **Array Type**       | 2D Matrix (Grid)                              |
# | **Algorithm**        | Depth First Search (DFS)                      |
# | **Approach**         | Flood Fill / Connected Components             |
# | **Technique**        | Recursion + Backtracking (Mark Visited Cells) |
# | **Time Complexity**  | **O(m × n)**                                  |
# | **Space Complexity** | **O(m × n)** (worst case recursion stack)     |


# ✅ Time Complexity: O(M × N)
# Where:

# M is the number of rows.

# N is the number of columns.

# Each cell is visited once:

# Either it's water ('0') and skipped.

# Or it's land ('1') and visited during DFS and marked as '2'.

# So, total work is proportional to the number of cells.

# ✅ Space Complexity: O(M × N) in worst case (recursive stack)
# DFS uses the call stack.

# In the worst case (e.g., one big island covering the whole grid), the recursion stack can go as deep as M × N.

# If iterative DFS (using a stack) is used, the space complexity is also O(M × N).
 
