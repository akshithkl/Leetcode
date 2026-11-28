
class NumMatrix:

    def __init__(self, matrix):
        row = len(matrix)
        col = len(matrix[0])
        self.prefix = [[0] * (col + 1) for _ in range(row + 1)]

        for r in range(1, row + 1):
            for c in range(1, col + 1):
                self.prefix[r][c] = (matrix[r-1][c-1] 
                                    + self.prefix[r-1][c] 
                                    + self.prefix[r][c-1] 
                                    - self.prefix[r-1] [c-1])

    def sumRegion(self, row1: int, col1: int, row2: int, col2: int) -> int:
        res =  (self.prefix[row2+1][col2+1] 
                - self.prefix[row1][col2+1] 
                - self.prefix[row2+1][col1] 
                +self.prefix[row1][col1] )
        return res

matrix = [
  [3, 0, 1, 4, 2],  
  [5, 6, 3, 2, 1],  
  [1, 2, 0, 1, 5],  
  [4, 1, 0, 1, 7],  
  [1, 0, 3, 0, 5]   
]
obj = NumMatrix(matrix)
print(obj.sumRegion(2, 1, 4, 3))  # Output: 8 (2 + 0 + 1 + 0 + 3 + 0)
print(obj.sumRegion(1, 1, 2, 2))  # Output: 11 (6 + 3 + 2 + 0)
print(obj.sumRegion(1, 2, 2, 4))  # Output: 12 (3 + 2 + 1 + 0 + 1 + 5)  


# | Aspect               | Value                        |
# | -------------------- | ---------------------------- |
# | **Problem Type**     | 2D Range Sum Query           |
# | **Array Type**       | 2D Integer Array             |
# | **Algorithm**        | Prefix Sum (2D)              |
# | **Approach**         | Precomputation               |
# | **Technique**        | Storing 2D prefix sums       |
# | **Time Complexity**  | O(1) for each query          |
# | **Space Complexity** | O(m * n)                     |

        

# prefix = [[0, 0, 0, 0, 0, 0],
#           [0, 3, 3, 4, 8, 10], 
#           [0, 8, 14, 18, 24, 27],
#           [0, 9, 17, 21, 28, 36], 
#           [0, 13, 22, 26, 34, 49],
#           [0, 14, 23, 30, 38, 58]]