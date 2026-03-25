class Solution:
    def longestPalindrome(self, s: str) -> str:
        n = len(s)
        if n == 0:
            return ""
        
        # dp[i][j] = True if s[i..j] is palindrome
        dp = [[False] * n for _ in range(n)]
        
        start, max_len = 0, 1   # track best palindrome
        
        # Base case: single characters
        for i in range(n):
            dp[i][i] = True
        
        # Base case: length 2
        for i in range(n - 1):
            if s[i] == s[i+1]:
                dp[i][i+1] = True
                start, max_len = i, 2
        
        # Fill table for length >= 3
        for length in range(3, n + 1):     # substring length
            for i in range(n - length + 1):
                j = i + length - 1         # end index
                
                if s[i] == s[j] and dp[i+1][j-1]:
                    dp[i][j] = True
                    if length > max_len:
                        start, max_len = i, length
        
        return s[start:start + max_len]

s = "babad"
print(Solution().longestPalindrome(s))  # Output: "bab" or "aba"

# | Aspect               | Complexity        |
# | -------------------- | ----------------- |
# | **Time Complexity**  | O(n^2)            |
# | **Space Complexity** | O(n^2)            |
# Longest Palindromic Subsequence Problem
#  dp longest palindromic subsequence dp

