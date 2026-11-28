class Solution:
    def maxCoins(self, piles):
        piles.sort()

        my_val = 0
        while len(piles) > 2:
            my_val += piles[-2]

            piles.pop(0)
            piles.pop()
            piles.pop()
        
        return my_val

piles = [2,4,1,2,7,8]
sol = Solution()
print(sol.maxCoins(piles))