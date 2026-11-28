class Solution:
    def longestPalindrome(self, s: str) -> str:
        res = ""

        for i in range(len(s)):

            # Case 1: Odd length palindrome
            l = r = i

            while l >= 0 and r < len(s) and s[l] == s[r]:
                if r - l + 1 > len(res):
                    res = s[l:r+1]

                l -= 1
                r += 1

            # Case 2: Even length palindrome
            l = i
            r = i + 1

            while l >= 0 and r < len(s) and s[l] == s[r]:
                if r - l + 1 > len(res):
                    res = s[l:r+1]

                l -= 1
                r += 1

        return res


s = "babad"
print(Solution().longestPalindrome(s))