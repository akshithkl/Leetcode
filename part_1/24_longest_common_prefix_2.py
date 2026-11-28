class Solution:
    def longestCommonPrefix(self, strs):

        res = ""

        for i in range(len(strs[0])):

            chars = {}

            for s in strs:

                if i >= len(s):
                    return res

                if s[i] in chars:
                    chars[s[i]] += 1
                else:
                    chars[s[i]] = 1

            if len(chars) == 1:
                res += strs[0][i]
            else:
                return res

        return res


a = Solution()

c = ["flore", "flow", "flight"]

print(a.longestCommonPrefix(c))