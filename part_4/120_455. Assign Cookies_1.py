class Solution:
    def findContentChildren(self, g, s) -> int:
        g.sort()
        s.sort()

        i = 0
        j = 0
        count = 0

        while i < len(g) and j < len(s):

            if s[j] >= g[i]:
                # Cookie can satisfy this child
                count += 1
                i += 1
                j += 1
            else:
                # Cookie is too small
                j += 1

        return count
    
g = [10,9,8,7]
s = [5,6,7,8]
print(Solution().findContentChildren(g, s))