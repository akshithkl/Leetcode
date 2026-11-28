from heapq import heappush, heappop

class Solution:
    def topKFrequent(self, words: list[str], k: int) -> list[str]:
        d = {}
        hq = []

        # Step 1: Count frequency of each word
        for w in words:
            d[w] = d.get(w, 0) + 1

        # Step 2: Build heap
        for key, val in d.items():
            heappush(hq, (-val, key))

        # Step 3: Extract top k frequent words
        res = []

        while k > 0:
            val, key = heappop(hq)
            res.append(key)
            k -= 1

        return res



words = ["i", "love", "leetcode", "i", "love", "coding"]
k = 2

obj = Solution()
ans = obj.topKFrequent(words, k)

print( ans)

# Hash Table / Heap (Priority Queue)/Sorting

# Time  complexity: O(Nlog⁡N)O(NlogN)
# Space  complexity: O(N)O(N)