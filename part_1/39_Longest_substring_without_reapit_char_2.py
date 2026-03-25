class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        max_length = 0
        
        for i in range(len(s)):
            seen = set()
            current_length = 0
            for j in range(i, len(s)):
                if s[j] in seen:
                    break
                seen.add(s[j])
                current_length += 1
                max_length = max(max_length, current_length)
        
        return max_length

# Test
s = Solution()
print(s.lengthOfLongestSubstring("abcabcbb"))  # Output: 3
print(s.lengthOfLongestSubstring("bbab"))      # Output: 2


# Bruteforce