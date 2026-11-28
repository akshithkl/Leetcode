class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seen = {}
        length = 0

        left = 0
        for right in range(len(s)):
            while s[right] in seen:
                seen[s[left]] -= 1 
                
                if seen[s[left]] == 0:
                    del seen[s[left]]
                left += 1
            
            length = max(length, right - left + 1)
            seen[s[right]] = 1
        
        return length
            

s = "abacbcbb"
sol = Solution()
print(sol.lengthOfLongestSubstring(s))


# | Aspect               | Value                                                                           |
# | -------------------- | -------------------------------------------------------------------------------|
# | **Problem Type**     | Longest Substring / String                                                       |
# | **Array Type**       | Variable-Size Sliding Window                                                     |
# | **Algorithm**        | Sliding Window                                                                   |
# | **Approach**         | Expand the right pointer; if a duplicate is found, shrink the left pointer until 
# the window contains only unique characters.                             |
# | **Technique**        | Hash Map (or Hash Set) + Two Pointers                                            |
# | **Time Complexity**  | **O(n)**                                                                         |
# | **Space Complexity** | **O(min(n, m))** where `m` is the size of the character set (e.g., 128 for ASCII,
#  256 for Extended ASCII, or the number of possible Unicode characters). |
