from heapq import heappop, heappush
class Solution:
    def countPaths(self, n: int, roads) -> int:
        MOD = 10**9 + 7

        graph = [[] for _ in range(n)]

        for u, v, w in roads:
            graph[u].append((v, w))
            graph[v].append((u, w))

        dist = [float('inf')] * n
        ways = [0] * n

        dist[0] = 0
        ways[0] = 1

        heap = [(0, 0)]   # (distance, node)

        while heap:
            d, node = heappop(heap)

            if d > dist[node]:
                continue

            for nei, w in graph[node]:
                new_dist = d + w

                if new_dist < dist[nei]:
                    dist[nei] = new_dist
                    ways[nei] = ways[node]
                    heappush(heap, (new_dist, nei))

                elif new_dist == dist[nei]:
                    ways[nei] = (ways[nei] + ways[node]) % MOD

        return ways[n - 1]


n = 7
roads = [[0,6,7],[0,1,2],[1,2,3],[1,3,3],[6,3,3],[3,5,1],[6,5,1],[2,5,1],[0,4,5],[4,6,2]]

sol = Solution()
print(sol.countPaths(n, roads))