import heapq

def findKthLargest(nums, k):
    min_heap = []

    for num in nums:
        heapq.heappush(min_heap, num)

        # keep heap size = k
    while len(min_heap) > k:    
        heapq.heappop(min_heap)

    return min_heap[0]


# Example
nums = [3,2,1,5,6,4]
k = 2
print(findKthLargest(nums, k))   # Output: 5

# | Aspect               | Value                            |
# | -------------------- | -------------------------------- |
# | **Problem Type**     | Selection / Top-K Problem        |
# | **Array Type**       | 1D Array (Unsorted Array)        |
# | **Algorithm**        | Heap (Min Heap / Priority Queue) |
# | **Approach**         | Maintain Heap of Size `k`        |
# | **Technique**        | Greedy + Heap Pruning            |
# | **Time Complexity**  | **O(n log k)**                   |
# | **Space Complexity** | **O(k)**                         |

