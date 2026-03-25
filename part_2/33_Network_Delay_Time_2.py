class Solution:
    def networkDelayTime(self, times, n, k):
        # Step 1: Build adjacency list
        edges = {}
        for u, v, w in times:
            if u not in edges:
                edges[u] = []
            edges[u].append((v, w))

        # Step 2: Custom min-heap implementation using list
        def heappush(heap, item):
            heap.append(item)
            i = len(heap) - 1
            while i > 0:
                parent = (i - 1) // 2
                if heap[i][0] < heap[parent][0]:
                    heap[i], heap[parent] = heap[parent], heap[i]
                    i = parent
                else:
                    break

        def heappop(heap):
            if len(heap) == 1:
                return heap.pop()
            root = heap[0]
            heap[0] = heap.pop()
            i = 0
            while True:
                left = 2 * i + 1
                right = 2 * i + 2
                smallest = i
                if left < len(heap) and heap[left][0] < heap[smallest][0]:
                    smallest = left
                if right < len(heap) and heap[right][0] < heap[smallest][0]:
                    smallest = right
                if smallest != i:
                    heap[i], heap[smallest] = heap[smallest], heap[i]
                    i = smallest
                else:
                    break
            return root

        # Step 3: Dijkstra's algorithm
        minHeap = [(0, k)]  # (distance, node)
        visited = set()
        t = 0

        while minHeap:
            curr_w, node = heappop(minHeap)
            if node in visited:
                continue
            visited.add(node)
            t = max(t, curr_w)

            if node in edges:
                for neighbor, weight in edges[node]:
                    if neighbor not in visited:
                        heappush(minHeap, (curr_w + weight, neighbor))

        return t if len(visited) == n else -1



times = [[2, 1, 1], [2, 3, 1], [3, 4, 1]]
n = 4
k = 2

sol = Solution()
result = sol.networkDelayTime(times, n, k)
print("Network Delay Time:", result)
