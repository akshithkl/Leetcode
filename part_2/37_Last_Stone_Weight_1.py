# Last Stone Weight problem using heapq (Min-Heap used as Max-Heap)

import heapq
from typing import List

class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        # Convert all stone weights to negative to simulate max-heap
        stones = [-s for s in stones]
        
        # Create a heap (min-heap on negative values = max-heap)
        heapq.heapify(stones)

        # Keep smashing two heaviest stones until <= 1 remains
        while len(stones) > 1:
            first = heapq.heappop(stones)   # heaviest stone (most negative)
            second = heapq.heappop(stones)  # second heaviest stone

            # If they are not equal, push the difference back
            if first != second:
                heapq.heappush(stones, first - second)  # still negative value

        # If no stone is left, return 0; otherwise return absolute value
        return abs(stones[0]) if stones else 0

# Example usage

s = Solution()
stones = [2, 7, 4, 1, 8, 1]
result = s.lastStoneWeight(stones)
print("Last Stone Weight:", result)


# | **Aspect**           | **Details**                                                                                                                                   |
# | -------------------- | --------------------------------------------------------------------------------------------------------------------------------------------- |
# | **Approach**         | Greedy + Max-Heap (simulated using min-heap by negating values)                                                                               |
# | **Heap Type**        | Min-heap (used as Max-heap by storing negative values)                                                                                        |
# | **Library Used**     | `heapq` (Python's built-in min-heap implementation)                                                                                           |
# | **Key Operations**   | - Convert values to negatives<br>- `heapify` to build max-heap<br>- `heappop` two heaviest stones<br>- If not equal, push back the difference |
# | **Loop Condition**   | `while len(stones) > 1:` — until 1 or 0 stones remain                                                                                         |
# | **Final Return**     | `abs(stones[0])` if one stone remains; else return `0`                                                                                        |
# | **Time Complexity**  | `O(n log n)`                                                                                                                                  |
# | **Space Complexity** | `O(n)`                                                                                                                                        |
# | **Why Greedy?**      | Always smash the two heaviest stones for optimal reduction                                                                                    |



        