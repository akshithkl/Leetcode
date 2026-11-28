class Solution:
    def maxRepeating(self, sequence: str, word: str) -> int:
        ans = 0
        cur = word

        while cur in sequence:
            ans += 1
            cur += word

        return ans

sequence = "ababc"
word = "ab"
print(Solution().maxRepeating(sequence, word))