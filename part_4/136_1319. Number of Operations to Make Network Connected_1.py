
def makeConnected(n, connections):

    # Step 1: Check if enough cables exist
    if len(connections) < n - 1:
        return -1

    # Step 2: Initialize DSU
    parent = list(range(n))
    rank = [0] * n

    # Step 3: Find with path compression
    def find(x):
        if parent[x] != x:
            parent[x] = find(parent[x])
        return parent[x]

    # Step 4: Union by rank
    def union(a, b):

        root_a = find(a)
        root_b = find(b)

        if root_a == root_b:
            return False

        if rank[root_a] < rank[root_b]:
            parent[root_a] = root_b

        elif rank[root_a] > rank[root_b]:
            parent[root_b] = root_a

        else:
            parent[root_b] = root_a
            rank[root_a] += 1

        return True

    # Step 5: Process connections
    for a, b in connections:
        union(a, b)

    # Step 6: Count components
    components = 0

    for i in range(n):
        if find(i) == i:
            components += 1

    # Step 7: Minimum operations
    return components - 1


# Example
n = 4
connections = [[0, 1], [0, 2], [1, 2]]

print(makeConnected(n, connections))



# | Aspect               | Value                                  |
# | -------------------- | -------------------------------------- |
# | Problem Type         | Graph Connectivity                      |
# | Array Type           | Edge List (connections)                  |
# | Algorithm            | Union-Find (DSU)                         |
# | Approach             | Greedy + Component Counting              |
# | Technique            | Path Compression + Union by Rank          |
# | Time Complexity      | O(N + M × α(N))                          |
# | Space Complexity     | O(N)                                     |
# ```