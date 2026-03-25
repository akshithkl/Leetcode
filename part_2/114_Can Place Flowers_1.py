class Solution:
    def canPlaceFlowers(self, flowerbed, n):
        f = [0] + flowerbed + [0]

        for i in range(1, len(f)-1):
            if f[i-1] == 0 and f[i] == 0 and f[i+1] == 0:
                f[i] = 1
                n -= 1
        return n <= 0

flowerbed = [1,0,0,0,1]
n = 1
print(Solution().canPlaceFlowers(flowerbed, n))
# | **Aspect**             | **Details**                                                                  |
# | ---------------------- | ---------------------------------------------------------------------------- |
# | **Algorithm Approach** | Greedy Algorithm                                                             |
# | **Technique**          | Simulation / Iterative Placement                                             |
# | **Time Complexity**    | **O(m)** → where `m = len(flowerbed)`, since we scan the array once          |
# | **Space Complexity**   | **O(m)** (because of padded array `f`), can be optimized to **O(1)** inplace |
# | **Key Idea**           | Place a flower immediately when possible (`f[i-1] == f[i] == f[i+1] == 0`)   |
