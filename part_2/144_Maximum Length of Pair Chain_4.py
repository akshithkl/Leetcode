from itertools import combinations

class Solution:
    def findLongestChain(self, pairs):
        n = len(pairs)
        pairs.sort(key=lambda x: x[0])  # sort for consistency
        best = 0

        # Try all subsets using bitmask
        for mask in range(1 << n):
            subseq = []
            for i in range(n):
                if mask & (1 << i):
                    subseq.append(pairs[i])

            # Check if subsequence is a valid chain
            valid = True
            for j in range(1, len(subseq)):
                if subseq[j-1][1] >= subseq[j][0]:
                    valid = False
                    break

            if valid:
                best = max(best, len(subseq))

        return best

pairs = [[1,2],[2,3],[3,4]]
print(Solution().findLongestChain(pairs))  # Output: 2

# | **Aspect**             | **Details**                                                                       |
# | ---------------------- | --------------------------------------------------------------------------------- |
# | **Algorithm**          | Bitmasking (Brute Force)                                                          |
# | **Approach/Technique** | Generate all subsets and check for valid chains                                  |
# | **Time Complexity**    | **O(n * 2^n)** where n is the number of pairs                                    |
# | **Space Complexity**   | **O(n)** for storing the current subsequence                                      |
# | **Key Idea**           | Generate all possible subsets of pairs and validate each to find the longest chain |
