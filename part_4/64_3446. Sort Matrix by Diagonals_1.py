from collections import defaultdict

class Solution:
    def sortMatrix(self, grid):
        n = len(grid)

        diag = defaultdict(list)

        # Collect values
        for r in range(n):
            for c in range(n):
                diag[r - c].append(grid[r][c])

        # Sort
        for d in diag:
            if d >= 0:
                diag[d].sort()
            else:
                diag[d].sort(reverse=True)

        # Refill matrix
        for r in range(n):
            for c in range(n):
                grid[r][c] = diag[r - c].pop()

        return grid

grid = [[1,7,3],[9,8,2],[4,5,6]]

sol = Solution()
print(sol.sortMatrix(grid))

# | Aspect               | Value                                                        |
# | -------------------- | ------------------------------------------------------------ |
# | **Problem Type**     | Matrix                                                       |
# | **Array Type**       | 2D Array (Square Matrix)                                     |
# | **Algorithm**        | Sorting + Hash Map                                           |
# | **Approach**         | Group diagonals using `row - col`, sort them, and place back |
# | **Technique**        | Diagonal Traversal, HashMap (Dictionary), Sorting            |
# | **Time Complexity**  | O(n² log n)                                                  |
# | **Space Complexity** | O(n²)                                                        |
