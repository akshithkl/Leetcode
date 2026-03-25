class KruskalNoUF:
    def __init__(self, V):
        self.V = V
        self.edges = []

    def add_edge(self, u, v, w):
        self.edges.append((w, u, v))

    # DFS to check connectivity
    def dfs(self, graph, src, target, visited):
        if src == target:
            return True

        visited.add(src)

        for nei in graph[src]:
            if nei not in visited:
                if self.dfs(graph, nei, target, visited):
                    return True
        return False

    def kruskal(self):
        self.edges.sort()

        graph = {i: [] for i in range(self.V)}
        mst = []
        cost = 0

        for w, u, v in self.edges:
            visited = set()

            # check cycle using DFS
            if not self.dfs(graph, u, v, visited):
                graph[u].append(v)
                graph[v].append(u)
                mst.append((u, v, w))
                cost += w

        return mst, cost


# Example
g = KruskalNoUF(4)
g.add_edge(0,1,10)
g.add_edge(0,2,6)
g.add_edge(0,3,5)
g.add_edge(1,3,15)
g.add_edge(2,3,4)

print(g.kruskal())