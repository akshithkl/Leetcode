import heapq
from collections import defaultdict

class Solution:
    def findCheapestPrice(self, n, flights, src, dst, k):
        graph = defaultdict(list)
        for u, v, w in flights:
            graph[u].append((v, w))

        pq = [(0, src, 0)]  # (cost, node, stops)
        visited = dict()   # (node, stops) -> cost

        while pq:
            cost, node, stops = heapq.heappop(pq)

            if node == dst:
                return cost

            if stops > k:
                continue

            for nei, price in graph[node]:
                new_cost = cost + price
                state = (nei, stops + 1)

                if state not in visited or visited[state] > new_cost:
                    visited[state] = new_cost
                    heapq.heappush(pq, (new_cost, nei, stops + 1))

        return -1


n = 4
flights = [[0,1,100],[1,2,100],[2,0,100],[1,3,600],[2,3,200]]
src = 0
dst = 3
k = 1
sol = Solution()
print(sol.findCheapestPrice(n, flights, src, dst, k))


# | **Aspect**           | **Value**                                   |
# | -------------------- | ------------------------------------------- |
# | **Algorithm**        | Modified Dijkstra / BFS with Priority Queue |
# | **Approach**         | Cost-based traversal with stop constraint   |
# | **Technique**        | Graph + Min-Heap + State Tracking           |
# | **Time Complexity**  | `O(E log V)`                                |
# | **Space Complexity** | `O(V + E)`                                  |

# 🧠 Best Approach: Modified Dijkstra (BFS + Priority Queue)
# Why normal Dijkstra fails ❌:
# It doesn’t limit the number of stops
# So we modify it to:
# Track (cost, city, stops_used)
# Allow revisiting a city if stops differ