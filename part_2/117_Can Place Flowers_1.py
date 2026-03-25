class Solution:
    def canPlaceFlowers(self, flowerbed, n):
        empty = 0 if flowerbed[0] else 1
        for f in flowerbed:
            if f:
                n -= int((empty - 1)/ 2)
                empty = 0
            else:
                empty += 1
        n -= (empty) // 2
        return n <= 0
    
flowerbed = [1,0,0,0,1]
n = 1
print(Solution().canPlaceFlowers(flowerbed, n))

# | Metric             | Value                              |
# | ------------------ | ---------------------------------- |
# | Algorithm Approach | Greedy counting of gaps            |
# | Time Complexity    | **O(n)** (one pass over flowerbed) |
# | Space Complexity   | **O(1)**                           |
