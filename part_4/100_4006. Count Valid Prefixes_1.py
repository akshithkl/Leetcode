class Solution:
    def countValidPrefixes(self, s: str) -> int:
        zeroCount = 0
        OneCount = 0
        res = 0

        for c in s:
            if c == "0":
                zeroCount += 1
            else:
                OneCount += 1

            if abs(zeroCount - OneCount) <= 1:
                res += 1
                
        return res

s = "00101"
print(Solution().countValidPrefixes(s))