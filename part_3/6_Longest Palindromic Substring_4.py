class Solution:
    def longestPalindrome(self, s: str) -> str:
        n = len(s)
        if n == 0:
            return ""
        
        dp = [False] * n
        start, max_len = 0, 1
        
        for j in range(n):
            for i in range(j, -1, -1):  # from j down to 0
                if s[i] == s[j] and (j - i <= 2 or dp[i+1]):
                    dp[i] = True
                    if j - i + 1 > max_len:
                        start = i
                        max_len = j - i + 1
                else:
                    dp[i] = False
        
        return s[start:start + max_len]

s = "babad"
print(Solution().longestPalindrome(s))

#  1D DP array

# | Aspect               | Complexity        |
# | -------------------- | ----------------- |
# | **Time Complexity**  | O(n^2)            |
# | **Space Complexity** | O(n)              |
# Longest Palindromic Subsequence Problem
#  dp longest palindromic subsequence dp
# algorithm dp bottom up tabulation
# approaches dynamic programming
#  technique dynamic programming