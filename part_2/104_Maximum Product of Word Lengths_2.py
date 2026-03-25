from typing import List

class Solution:
    def maxProduct(self, words: List[str]) -> int:
        res = 0
        word_sets = [set(w) for w in words]   # Precompute char sets for each word

        for i in range(len(words)):
            for j in range(i+1, len(words)):
                if not (word_sets[i] & word_sets[j]):   # no common letters
                    res = max(res, len(words[i]) * len(words[j]))

        return res


words = ["abcw","baz","foo","bar","xtfn","abcdef"]
print(Solution().maxProduct(words))


# | Aspect | Details |
# | ----------------------- | ----------------------------------------------------------------------------------------- |
# | Algorithm Technique | Brute force pair comparison with Set Intersection |
# | Time Complexity | O(n² + nL) → O(nL) to build sets, O(n² * 26) ≈ O(n²) for comparisons (intersection) |
# | Space Complexity | O(nL) → store sets of characters for all words |