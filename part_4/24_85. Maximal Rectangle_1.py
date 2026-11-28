class Solution:
    def maximalRectangle(self, matrix):
        if not matrix:
            return 0
        
        cols = len(matrix[0])
        heights = [0] * (cols + 1)  # extra 0 for flush
        max_area = 0
        
        for row in matrix:
            # Build histogram
            for i in range(cols):
                if row[i] == '1':
                    heights[i] += 1
                else:
                    heights[i] = 0
            
            # Monotonic stack
            stack = []
            
            for i in range(cols + 1):
                while stack and heights[i] < heights[stack[-1]]:
                    h = heights[stack.pop()]
                    if not stack:
                        w = i
                    else:
                        w = i - stack[-1] - 1
                    max_area = max(max_area, h * w)
                
                stack.append(i)
        
        return max_area

matrix = [
  ["1","0","1","0","0"],    
  ["1","0","1","1","1"],    
  ["1","1","1","1","1"],    
  ["1","0","0","1","0"]
]
solution = Solution()   
print(solution.maximalRectangle(matrix))


# | Aspect               | Value                                                   |
# | -------------------- | ------------------------------------------------------- |
# | Problem Type         | Matrix + Histogram + Stack Problem                      |
# | Array Type           | 2D Binary Matrix → Converted to 1D Heights Array        |
# | Algorithm            | Monotonic Increasing Stack                              |
# | Approach             | Row-wise Histogram + Solve Largest Rectangle each row   |
# | Technique            | Stack (Next Smaller Element Left & Right implicitly)    |
# | Time Complexity      | O(rows × cols)                                          |
# | Space Complexity     | O(cols)                                                 |