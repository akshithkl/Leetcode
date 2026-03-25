class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        lenght = 0 
        i = len(s) - 1

        while i >= 0 and s[i] == " ":
            i -= 1
        
        while i >= 0 and s[i] != " ":
            lenght += 1
            i -= 1
        
        return lenght
s = "   fly me   to   the moon  "
a = Solution()
print(a.lengthOfLastWord(s))

# Time : O(n)
# Space : O(1)

# String traversal
# Two-pointer (from end)