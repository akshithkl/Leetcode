class Solution:
    def longestPalindrome(self, s: str) -> str:
        n = len(s)
        memo = {}
        
        def isPalindrome(i, j):
            if i >= j:
                return True
            if (i, j) in memo:
                return memo[(i, j)]
            
            memo[(i, j)] = (s[i] == s[j]) and isPalindrome(i+1, j-1)
            return memo[(i, j)]
        
        start, max_len = 0, 0
        
        for i in range(n):
            for j in range(i, n):
                if isPalindrome(i, j) and (j - i + 1) > max_len:
                    start = i
                    max_len = j - i + 1
        
        return s[start:start+max_len]

s = "babad"
print(Solution().longestPalindrome(s))  # Output: "bab" or "aba"

# | Aspect               | Complexity        |
# | -------------------- | ----------------- |
# | **Time Complexity**  | O(n^3)            |
# | **Space Complexity** | O(n^2)            |
# Longest Palindromic Subsequence Problem
#  dp longest palindromic subsequence dp
# algorithm dp top down memorization
# approaches dynamic programming
#  technique dynamic programming
