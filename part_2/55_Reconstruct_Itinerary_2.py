class Solution:
    def findItinerary(self, tickets):
        # Build adjacency list
        adj = {}
        for src, dst in tickets:
            if src not in adj:
                adj[src] = []
            adj[src].append(dst)

        # Sort the destinations in reverse so we can pop from the end (O(1))
        for src in adj:
            adj[src].sort(reverse=True)

        res = []

        def dfs(node):
            while node in adj and adj[node]:
                next_node = adj[node].pop()
                dfs(next_node)
            res.append(node)

        dfs("JFK")
        return res[::-1]

tickets = [["MUC","LHR"],["JFK","MUC"],["SFO","SJC"],["LHR","SFO"]]
print(Solution().findItinerary(tickets))

# | Property                      | Value                                 |
# | ----------------------------- | ------------------------------------- |
# | **Algorithm**                 | Hierholzer’s Algorithm                |
# | **Techniques**                | DFS + Postorder + Greedy Lex Sort     |
# | **Time Complexity**           | `O(n log n)`                          |
# | **Space Complexity**          | `O(n)`                                |
# | **Lexical Order Maintained?** | ✅ Yes, due to reverse sorting and pop |
