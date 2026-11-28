class Solution:
    def maxCoins(self, piles):
        piles.sort()
        return sum(piles[len(piles)//3::2]) 
    
piles = [2,4,1,2,7,8,9,10,11]
sol = Solution()
print(sol.maxCoins(piles))