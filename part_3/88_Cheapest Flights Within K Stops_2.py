import heapq

class Solution:
    def findCheapestPrice(self, n: int, flights, src: int, dst: int, k: int) -> int:
        graph = {}

        for u, v, w in flights:
            if u not in graph:
                graph[u] = []
            graph[u].append((v, w))

        hq = [(0, src, k + 1)]

        while hq:
            cost, node, stops = heapq.heappop(hq)

            if node == dst:
                return cost

            if stops == 0:
                continue

            if node not in graph:
                continue

            for nei, price in graph[node]:
                heapq.heappush(
                    hq,
                    (cost + price, nei, stops - 1)
                )

        return -1


n = 4
flights = [[0,1,100],[1,2,100],[2,0,100],[1,3,600],[2,3,200]]
src = 0
dst = 3
k = 1
sol = Solution()
print(sol.findCheapestPrice(n, flights, src, dst, k))