class Solution:
    def isPowerOfTwo(self, n: int) -> bool:
        if n <= 0:
            return False
        while n % 2 == 0:
            n //= 2
        return n == 1

n = 16
a = Solution()
print(a.isPowerOfTwo(n))    

# | Aspect               | Value                                   |
# | -------------------- | --------------------------------------- |
# | Algorithm Technique  | Iterative Division / Mathematical       |
# | Time Complexity      | **O(log n)**                            |
# | Space Complexity     | **O(1)**                                |

