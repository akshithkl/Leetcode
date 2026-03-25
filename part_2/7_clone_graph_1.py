# Definition for a Node.
class Node:
    def __init__(self, val=0, neighbors=None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []

    def __str__(self):
        return f'Node({self.val})'

    def print_graph(self, visited=None):
        if visited is None:
            visited = set()
        if self in visited:
            return
        visited.add(self)
        print(f'Node({self.val}) -> {[n.val for n in self.neighbors]}')
        for n in self.neighbors:
            n.print_graph(visited)

    def __hash__(self):  # Required for set() and dict() usage
        return hash(self.val)

    def __eq__(self, other):  # Required to compare nodes
        return isinstance(other, Node) and self.val == other.val


from typing import Optional

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        oldToNew = {}

        def dfs(node):
            if node in oldToNew:
                return oldToNew[node]

            copy = Node(node.val)
            oldToNew[node] = copy

            for nei in node.neighbors:
                copy.neighbors.append(dfs(nei))

            return copy

        return dfs(node) if node else None

# -------- Utility: Convert edges to Node graph --------
def build_graph_from_edges(adj_list):
    if not adj_list:
        return None

    nodes = {}
    for i in range(1, len(adj_list) + 1):
        nodes[i] = Node(i)

    for i, neighbors in enumerate(adj_list):
        nodes[i + 1].neighbors = [nodes[n] for n in neighbors]

    return nodes[1]  # Return the node with value 1 (starting point)


# -------- Main code to test in VS Code --------

    # Input adjacency list (edges)
    
edges = [[2, 4], [1, 3], [2, 4], [1, 3]]

original = build_graph_from_edges(edges)
print("Original Graph:")
original.print_graph()

sol = Solution()
cloned = sol.cloneGraph(original)
print("\nCloned Graph:")
cloned.print_graph()


# | Aspect               | Value                             |
# | -------------------- | --------------------------------- |
# | **Algorithm**        | DFS (Depth-First Search)          |
# | **Technique**        | Recursion + Memoization (HashMap) |
# | **Time Complexity**  | `O(N)`                            |
# | **Space Complexity** | `O(N)`                            |
# | **Use-case**         | Graph cloning with cycles         |
