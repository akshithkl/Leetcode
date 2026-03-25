from collections import Counter
class Solution:
    def commonChars(self, words):
        cnt = Counter(words[0])

        for w in words:
            cur_cnt = Counter(w)
            for c in cnt:
                cnt[c] = min(cnt[c], cur_cnt[c])
        
        res = []
        for c in cnt:
            for i in range(cnt[c]):
                res.append(c)
        return res

sol = Solution()
input_words = ["bella", "label", "roller"]
result = sol.commonChars(input_words)
print( result)


# | Category         | Answer                                                           |
# | ---------------- | ---------------------------------------------------------------- |
# | **Approach**     | Hashing + Greedy Frequency                                       |
# | **Time**         | `O(n * k)`                                                       |
# | **Space**        | `O(1)` (plus result `O(k)`)                                      |
# | **Suitable For** | Small alphabet (like a–z), counting character frequency problems |
