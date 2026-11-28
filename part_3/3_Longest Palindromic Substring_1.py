class Solution:
    def longestPalindrome(self, s: str) -> str:
        def isPalindrome(l,r):
            # maxLen = 0
            string = ""

            while l >= 0 and r < len(s) and s[l] == s[r]:

                # if (r - l +1) > maxLen:
                #     maxLen = r - l +1
                string = s[l:r+1]
                
                l -= 1
                r += 1
            
            return string
        

        res = ""
        for i in range(len(s)):
            odd = isPalindrome(i,i)
            even = isPalindrome(i,i+1)

            if len(odd) > len(res):
                res = odd
            if len(even) > len(res):
                res = even
        
        return res

s = "babad"
print(Solution().longestPalindrome(s))  # Output: "bab" or "aba"