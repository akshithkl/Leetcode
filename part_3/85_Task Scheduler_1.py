from typing import List
import heapq
from collections import Counter, deque

class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        count = Counter(tasks)
        maxHeap = [-cnt for cnt in count.values()]
        heapq.heapify(maxHeap)

        time = 0
        q = deque()  

        while maxHeap or q:
            time += 1

            if maxHeap:
                cnt = 1 + heapq.heappop(maxHeap) 
                if cnt:  
                    q.append([cnt, time + n])

            if q and q[0][1] <= time:
                heapq.heappush(maxHeap, q.popleft()[0])

        return time

tasks = ["A", "A", "A", "B", "B", "B"]
n = 2
    
# tasks = ["A","C","A","B","D","B"]
# n = 1
# tasks = ["A","A","A","B","B","B"]
# n = 2

# tasks = ["A", "B"]
# n = 4
print(Solution().leastInterval(tasks, n))



# | **Aspect**            | **Value**                                                                |
# | --------------------- | ------------------------------------------------------------------------ |
# | **Algorithm**         | Greedy Algorithm with Priority Queue (Max Heap) and Queue for Cooldown     |
# | **Approach**          | Task Scheduling with Cooldown Management                                      |
# | **Technique**         | Counter for Frequency Counting, Max Heap for Task Selection, Queue for Cooldown Tracking |
# | **Time Complexity**   | `O(T log T)` (where T is the number of unique tasks)                  |
# | **Space Complexity**  | `O(T)` (for the heap and queue storing unique tasks)                        |

