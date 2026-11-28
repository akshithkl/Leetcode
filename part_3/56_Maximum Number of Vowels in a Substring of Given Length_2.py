class Solution:
    def maxVowels(self, s: str, k: int) -> int:
    
        count = 0
        l = 0
        vowels = set("aeiou")

        for r in range(len(s)):

            if (r - l + 1) == k:
                c = 0
                for n in s[l:r+1]:
                    if n in vowels:
                        c += 1
                count = max(count, c)
                l += 1 


        return count
    
s = "abciiidef"
k = 3

sol = Solution()
print(sol.maxVowels(s, k))