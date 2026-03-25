class Solution:
    def convert(self, s: str, numRows: int) -> str:
        # Edge case
        if numRows == 1 or numRows >= len(s):
            return s

        rows = [""] * numRows
        row = 0
        direction = 1  # 1 = down, -1 = up

        for ch in s:
            rows[row] += ch

            # Change direction at boundaries
            if row == 0:
                direction = 1
            elif row == numRows - 1:
                direction = -1

            row += direction

        return "".join(rows)

s = "PAYPALISHIRING"
numRows = 4
sol = Solution()
print(sol.convert(s, numRows))  

# Zigzag Conversion
# | **Aspect**            | **Value**                                                                |
# | --------------------- | ------------------------------------------------------------------------ |
# | **Algorithm**         | Simulation                                                              |
# | **Approach**          | Row-wise Construction Using Direction Control                           |
# | **Technique**         | String Manipulation and List Usage                                       |
# | **Time Complexity**   | `O(n)` (where n is the length of the input string)                       |
# | **Space Complexity**  | `O(n)` (for the output list storing rows)                               |
