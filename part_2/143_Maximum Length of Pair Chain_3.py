from typing import List

class Solution:
    def findLongestChain(self, pairs: List[List[int]]) -> int:
        # Step 1: Sort pairs by their end value
        pairs.sort(key=lambda x: x[1])
        
        # Step 2: Greedily build the chain
        curr_end = float('-inf')
        chain_length = 0
        
        for left, right in pairs:
            if left > curr_end:
                chain_length += 1
                curr_end = right
        
        return chain_length

pairs = [[1,2],[2,3],[3,4]]
print(Solution().findLongestChain(pairs))  # Output: 2

# | **Aspect**             | **Details**                                                                       |
# | ---------------------- | --------------------------------------------------------------------------------- |
# | **Algorithm**          | Greedy (interval scheduling)                                                                   |
# | **Approach/Technique** | Sort by end values and select non-overlapping pairs                               |
# | **Time Complexity**    | **O(n log n)** due to sorting                                                     |
# | **Space Complexity**   | **O(1)** as we use only a few extra variables                                      |
# | **Key Idea**           | Sort pairs by their end values and iteratively select pairs that can extend the chain |
