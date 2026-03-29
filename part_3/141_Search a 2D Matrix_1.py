class Solution:
    def searchMatrix(self, matrix, target: int) -> bool:
        if not matrix or not matrix[0]:
            return False
        
        m = len(matrix)
        n = len(matrix[0])

        left = 0
        right = m * n - 1

        while left <= right:
            mid = (left + right) // 2

            value = matrix[mid // n][mid % n]

            if value == target:
                return True
            elif value < target:
                left = mid + 1
            else:
                right = mid - 1

        return False


matrix = [[1, 3, 5, 7], [10, 11, 16, 20], [23, 30, 34, 60]]
target = 3
s = Solution()
print(s.searchMatrix(matrix, target))

# | Aspect               | Value                                      |
# | -------------------- | ------------------------------------------ |
# | **Problem Type**     | Search Problem                             |
# | **Array Type**       | 2D Matrix (Sorted)                        |
# | **Algorithm**        | Binary Search                              |
# | **Approach**         | Treat 2D matrix as 1D array for binary search |
# | **Technique**        | Index Mapping (2D to 1D)                   |
# | **Time Complexity**  | O(log(m*n)) => O(log m + log n)           |
# | **Space Complexity** | O(1)                                       |
