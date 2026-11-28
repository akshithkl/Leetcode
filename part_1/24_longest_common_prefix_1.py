
class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:

        res =""

        for i in range(len(strs[0])): # this is i pointer to the character in the string
            for s in strs:
                if i == len(s) or s[i] != strs[0][i]:
                    return res
            
            # res += strs[0][i]
            res += s[i]
        
        return res

       
a = Solution()
c = ['flower', 'fluent', 'fl']
print(a.longestCommonPrefix(c))

        