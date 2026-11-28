from collections import Counter

class Solution:
    def uniqueLetterString(self, s: str) -> int:
        n = len(s)
        ans = 0

        for i in range(n):
            for j in range(i, n):
                # Current substring
                sub = s[i:j+1]

                # Count frequency of each character
                freq = Counter(sub)

                # Count unique characters
                for ch in freq:
                    if freq[ch] == 1:
                        ans += 1

        return ans

s = "ABA"
print(Solution().uniqueLetterString(s))
