class Solution:
    def setZeroes(self, matrix) -> None:
        rows, cols = len(matrix), len(matrix[0])

        # Step 1: Mark affected cells with a placeholder (-1)
        for r in range(rows):
            for c in range(cols):
                if matrix[r][c] == 0:
                    # mark row
                    for j in range(cols):
                        if matrix[r][j] != 0:
                            matrix[r][j] = -1
                    # mark col
                    for i in range(rows):
                        if matrix[i][c] != 0:
                            matrix[i][c] = -1

        # Step 2: Replace all placeholders with 0
        for r in range(rows):
            for c in range(cols):
                if matrix[r][c] == -1:
                    matrix[r][c] = 0


matrix = [[0,1,2,0],[3,4,5,2],[1,3,1,5]]
Solution().setZeroes(matrix)
print(matrix)

# | **Aspect**           | **Details**                                                                    |
# | -------------------- | ------------------------------------------------------------------------------ |
# | **Algorithm**        | Naïve brute force with placeholder marking                                     |
# | **Time Complexity**  | **O((m × n) × (m + n))** → because for each `0` we may traverse full row + col |
# | **Space Complexity** | **O(1)** (in-place, but uses marker values)                                    |
# | **Problem**          | Very slow when many zeros exist (each zero triggers full row+col traversal)    |
