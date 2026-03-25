class Solution:
    def findCheapestPrice(self, n: int, flights, src: int, dst: int, k: int) -> int:
        prices= [float("inf")] * n
        prices[src] = 0

        for i in range(k+1):
            tmpPrices = prices.copy()

            for s, d, p in flights:
                if prices[s] == float("inf"):
                    continue

                if prices[s] + p < tmpPrices[d]:
                    tmpPrices[d] =  prices[s] + p
            
            prices = tmpPrices
        
        if prices[dst] == float("inf"):
            return -1
        
        else:
            return prices[dst]
        
n = 4
flights = [[0,1,100],[1,2,100],[2,0,100],[1,3,600],[2,3,200]]
src = 0
dst = 3
k = 1
sol = Solution()
print(sol.findCheapestPrice(n, flights, src, dst, k))


    
# | **Aspect**           | **Value**              |
# | -------------------- | ---------------------- |
# | **Algorithm**        | Bellman-Ford (limited) |
# | **Time Complexity**  | `O(k × E)`             |
# | **Space Complexity** | `O(V)`                 |
