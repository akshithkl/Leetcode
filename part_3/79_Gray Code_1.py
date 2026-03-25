class Solution:
    def grayCode(self, n: int):
        res = []
        for i in range(1 << n):
            res.append(i ^ (i >> 1))
        return res
n = 2
a = Solution()
print(a.grayCode(n))

# Time : O(2^n)
# Space : O(2^n)
# Bit Manipulation
