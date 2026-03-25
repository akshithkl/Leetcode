class Solution:
    def setZeroes(self, matrix) -> None:
        rows, cols = len(matrix), len(matrix[0])
        zero_rows = set()
        zero_cols = set()

        # Step 1: Find rows and cols that need to be zeroed
        for r in range(rows):
            for c in range(cols):
                if matrix[r][c] == 0:
                    zero_rows.add(r)
                    zero_cols.add(c)

        # Step 2: Set rows to zero
        for r in zero_rows:
            for c in range(cols):
                matrix[r][c] = 0

        # Step 3: Set columns to zero
        for c in zero_cols:
            for r in range(rows):
                matrix[r][c] = 0

matrix = [[0,1,2,0],[3,4,5,2],[1,3,1,5]]
Solution().setZeroes(matrix)
print(matrix)



# | **Aspect**             | **Details**                                            |
# | ---------------------- | ------------------------------------------------------ |
# | **Algorithm**          | Brute Force (store zero rows & cols, then update)      |
# | **Approach/Technique** | Two-pass matrix traversal with extra memory            |
# | **Time Complexity**    | **O(m × n)** (two traversals of the matrix)            |
# | **Space Complexity**   | **O(m + n)** (to store zero row and column indices)    |
# | **Key Idea**           | Use extra sets to remember which rows/cols to zero out |
