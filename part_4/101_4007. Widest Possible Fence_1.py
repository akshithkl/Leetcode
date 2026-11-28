from collections import Counter, defaultdict
class Solution:
    def maximumWidth(self, planks: list[int]) -> int:
        cnt = Counter(planks)
        vals = list(cnt.keys())

        width = defaultdict(int)

        for h, c in cnt.items():
            width[h] += c

        m = len(vals)

        for i in range(m):
            a = vals[i]

            width[a + a] += cnt[a] // 2

            for j in range(i + 1, m):
                b = vals[j]
                width[a + b] += min(cnt[a], cnt[b])

        return max(width.values())

planks = [1,3,2,5,7,5,4,2,1]

print(Solution().maximumWidth(planks))