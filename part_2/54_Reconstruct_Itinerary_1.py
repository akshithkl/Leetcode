from  collections import defaultdict
import heapq
class Solution:
    def findItinerary(self, tickets):
        adj = defaultdict(list)
        
        # Use a min-heap for each src to maintain lexicographical order
        for src, dst in tickets:
            heapq.heappush(adj[src], dst)

        res = []

        def dfs(src):
            while adj[src]:
                next_dest = heapq.heappop(adj[src])
                dfs(next_dest)
            res.append(src)

        dfs("JFK")
        return res[::-1]

tickets = [["MUC","LHR"],["JFK","MUC"],["SFO","SJC"],["LHR","SFO"]]
print(Solution().findItinerary(tickets))

# | Part               | Complexity                                            |
# | ------------------ | ----------------------------------------------------- |
# | **Time**           | `O(n log n)`                                          |
# | **Space**          | `O(n)`                                                |
# | **Technique Used** | DFS + Min-Heap                                        |
# | **Algorithm**      | Hierholzer’s Algorithm (Eulerian Path) with Lex Order |
