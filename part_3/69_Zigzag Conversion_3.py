class Solution:
    def convert(self, s: str, numRows: int) -> str:
        if numRows == 1:
            return s

        n = len(s)
        cols = n  # worst case
        matrix = [[""] * cols for _ in range(numRows)]

        row, col = 0, 0
        down = True
        

        for ch in s:
            matrix[row][col] = ch

            if down:
                if row == numRows - 1:
                    down = False
                    row -= 1
                    col += 1
                else:
                    row += 1
            else:
                if row == 0:
                    down = True
                    row += 1
                else:
                    row -= 1
                    col += 1

        # Read row-wise
        res = ""
        for r in range(numRows):
            for c in range(cols):
                if matrix[r][c] != "":
                    res += matrix[r][c]

        return res

s = "PAYPALISHIRING"
numRows = 4
sol = Solution()
print(sol.convert(s, numRows))

# Zigzag Conversion
# | **Aspect**            | **Value**                                                                |
# | --------------------- | ------------------------------------------------------------------------ |
# | **Algorithm**         | Simulation                                                              |
# | **Approach**          | Matrix Construction and Row-wise Reading                                |
# | **Technique**         | 2D List Manipulation and String Construction                            |
# | Time   | **O(numRows × n)** → **O(n²)** worst |
# | Space  | **O(numRows × n)** → **O(n²)** worst |
