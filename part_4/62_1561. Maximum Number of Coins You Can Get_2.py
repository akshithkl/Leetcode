class Solution:
    def maxCoins(self, piles):
        piles.sort()

        res = 0
        left = 0
        right = len(piles) - 2

        while left < right:
            res += piles[right]
            left += 1
            right -= 2

        return res

piles = [2,4,1,2,7,8]
sol = Solution()
print(sol.maxCoins(piles))