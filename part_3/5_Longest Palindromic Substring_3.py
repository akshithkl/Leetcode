class Solution:
    def longestPalindrome(self, s: str) -> str:
        if not s:
            return ""
        
        start, end = 0, 0  # track best substring
        
        def expandAroundCenter(left, right):
            while left >= 0 and right < len(s) and s[left] == s[right]:
                left -= 1
                right += 1
            # return length
            return right - left - 1
        
        for i in range(len(s)):
            len1 = expandAroundCenter(i, i)      # odd length
            len2 = expandAroundCenter(i, i + 1)  # even length
            max_len = max(len1, len2)
            
            if max_len > end - start:
                start = i - (max_len - 1) // 2
                end = i + max_len // 2
        
        return s[start:end+1]

s = "babad"
print(Solution().longestPalindrome(s))  # Output: "bab" or "aba


# Algorithm approach: Expand Around Center
# Time Complexity: O(n²)
# Space Complexity: O(1) (constant space)