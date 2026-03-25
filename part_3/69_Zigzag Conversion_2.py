class Solution:
    def convert(self, s: str, numRows: int) -> str:
        if numRows == 1 or numRows >= len(s):
            return s

        res = ""
        for r in range(numRows):
            increment = 2 * (numRows - 1)
            for i in range(r, len(s), increment):
                res += s[i]

                if r > 0 and r < numRows - 1 and i + increment - 2 * r < len(s):
                    res += s[i + increment - 2 * r]
        
        return res

s = "PAYPALISHIRING"
numRows = 4
sol = Solution()
print(sol.convert(s, numRows))

# Zigzag Conversion
# | **Aspect**            | **Value**                                                                |
# | --------------------- | ------------------------------------------------------------------------ |
# | **Algorithm**         | Simulation                                                              |
# | **Approach**          | Row-wise Construction Using Calculated Indices                          |
# | **Technique**         | String Manipulation and Iteration                                        |
# | **Time Complexity**   | `O(n)` (where n is the length of the input string)                       |
# | **Space Complexity**  | `O(1)` (for the output string)                                           |
