class Solution:
    def maximalRectangle(self, matrix):
        if not matrix:
            return 0
        
        rows, cols = len(matrix), len(matrix[0])
        max_area = 0

        for r1 in range(rows):
            for c1 in range(cols):
                
                if matrix[r1][c1] == '0':
                    continue
                
                for r2 in range(r1, rows):
                    for c2 in range(c1, cols):
                        
                        if self.isAllOnes(matrix, r1, c1, r2, c2):
                            area = (r2 - r1 + 1) * (c2 - c1 + 1)
                            max_area = max(max_area, area)
        
        return max_area

    def isAllOnes(self, mat, r1, c1, r2, c2):
        for i in range(r1, r2 + 1):
            for j in range(c1, c2 + 1):
                if mat[i][j] == '0':
                    return False
        return True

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
# | Problem Type         | Matrix + Brute Force Problem                            |
# | Array Type           | 2D Binary Matrix                                        |
# | Algorithm            | Brute Force (Check all rectangles)                      |
# | Approach             | Nested Loops to Check All Possible Rectangles           |
# | Technique            | Check Each Rectangle for All '1's                       |
# | Time Complexity      | O(rows^2 × cols^2 × (rows × cols)) = O(rows^3 × cols^3) |
# | Space Complexity     | O(1)                                                   |
    