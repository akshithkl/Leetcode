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

# | **Aspect**             | **Details**                                                                                                                                        |
# | ---------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------- |
# | **Algorithm Approach** | Greedy Algorithm                                                                                                                                   |
# | **Technique**          | Counting Consecutive Zeros + Arithmetic Placement                                                                                                  |
# | **Time Complexity**    | **O(m)** → single scan of `flowerbed`, where `m = len(flowerbed)`                                                                                  |
# | **Space Complexity**   | **O(1)** → no extra array created, only variables used                                                                                             |
# | **Key Idea**           | Count consecutive `0`s (empty spots). Every block of length `k` can hold about `⌊(k-1)/2⌋` flowers between existing ones. Handle edges separately. |
