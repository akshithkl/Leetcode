
import heapq
class Solution:
    def findTheCity(self, n: int, edges: list[list[int]], distanceThreshold: int) -> int:
        graph = [[] for _ in range(n)]

        for u, v, w in edges:
            graph[u].append((v, w))
            graph[v].append((u, w))

        answer = -1
        min_count = float("inf")

        # Step 2: Run Dijkstra from every city
        for source in range(n):

            dist = [float("inf")] * n
            dist[source] = 0

            hq = [(0, source)]

            while hq:

                weight, node = heapq.heappop(hq)

                # Ignore outdated heap entries
                if weight != dist[node]:
                    continue

                for nei, wei in graph[node]:

                    new_dist = weight + wei

                    if new_dist < dist[nei] and new_dist <= distanceThreshold:

                        dist[nei] = new_dist

                        heapq.heappush(hq, (new_dist, nei))

            # Step 3: Count reachable cities
            count = 0

            for city in range(n):

                if city != source and dist[city] <= distanceThreshold:
                    count += 1

            # Step 4: Select answer
            if count <= min_count:
                min_count = count
                answer = source

        return answer


            

        
n = 4
edges = [[0,1,3],[1,2,1],[1,3,4],[2,3,1]]
distanceThreshold = 4

print(Solution().findTheCity(n,edges,distanceThreshold))


# Dijkstra
#  it is bruteforce
# Complexity	Value
# Time	\(O(V(E+V)\log V)\)
# Space	\(O(V+E)\)