class Solution:
    def minPrice(self, prices: list[int], discounts: list[int]) -> float:
        NewPrices = sorted(prices, reverse = True)
        NewDiscounts = sorted(discounts, reverse = True)
        n = len(prices)

        arr = []
        for i in range(n):
            if i < len(discounts):
                v = (NewPrices[i] * (100 - NewDiscounts[i])) / 100
                arr.append(v)

            else:
                arr.append(NewPrices[i])

        res = 0
        for n in arr:
            res += n

        return float(res)
            
            
                
prices = [10,30,21]
discounts = [50,60]

print(Solution().minPrice(prices, discounts))