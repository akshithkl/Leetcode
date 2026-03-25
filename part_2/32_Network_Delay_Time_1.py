import heapq
import collections

class Solution:
    def networkDelayTime(self, times, n, k):
        edges = collections.defaultdict(list)
        for u, v, w in times:
            edges[u].append((v, w))  # adjacency list: u -> (v, w)
        
        minHeap = [(0, k)]  # (distance, node)
        visit = set()
        t = 0
        
        while minHeap:
            curr_w, node = heapq.heappop(minHeap)
            if node in visit:
                continue
            visit.add(node)
            t = max(t, curr_w)

            for neighbor, weight in edges[node]:
                if neighbor not in visit:
                    heapq.heappush(minHeap, (curr_w + weight, neighbor))
        
        return t if len(visit) == n else -1


times = [[2, 1, 1], [2, 3, 1], [3, 4, 1]]
n = 4
k = 2

sol = Solution()
result = sol.networkDelayTime(times, n, k)
print("Network Delay Time:", result)


# | Item                 | Value                              |
# | -------------------- | ---------------------------------- |
# | **Algorithm**        | Dijkstra’s Algorithm               |
# | **Approach**         | Greedy + Min-Heap (Priority Queue) |
# | **Time Complexity**  | `O(E * log V)`                     |
# | **Space Complexity** | `O(E + V)`                         |
