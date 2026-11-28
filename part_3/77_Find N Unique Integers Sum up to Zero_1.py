class Solution:
    def sumZero(self, n: int):
        res = []
        for i in range(1, n // 2 + 1):
            res.append(i)
            res.append(-i)
        
        if n % 2 == 1:
            res.append(0)
        
        return res

n = 5
a = Solution() 
print(a.sumZero(n))

# | Aspect               | Value                                   |
# | -------------------- | --------------------------------------- |
# | Algorithm Technique  | Mathematical / Constructive             |
# | Time Complexity      | **O(n)**                                |
# | Space Complexity     | **O(n)**                                |
