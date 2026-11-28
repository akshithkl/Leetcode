class Solution:
    def longestPalindrome(self, s: str) -> str:
        ans = ""

        for i in range(len(s)):

            # Odd length palindrome
            l = i
            r = i

            # Expand around center for odd length palindrome
            while l >= 0 and r < len(s) and s[l] == s[r]:
                if r - l + 1 > len(ans):
                    ans = s[l:r+1]

                l -= 1
                r += 1

            # Even length palindrome
            l = i
            r = i + 1

            # Expand around center for even length palindrome
            while l >= 0 and r < len(s) and s[l] == s[r]:
                if r - l + 1 > len(ans):
                    ans = s[l:r+1]

                l -= 1
                r += 1

        return ans

a = Solution()
print(a.longestPalindrome("ababaab"))

# | Aspect | Value |
# | -------------------- | ------------------------------------------ |
# | Problem Type | String / Palindrome Problem |
# | Array Type | Substring |
# | Algorithm | Expand Around Center |
# | Approach | Expand from middle and check palindrome |
# | Technique | Two Pointers |
# | Time Complexity | O(n²) |
# | Space Complexity | O(1) |