class Solution:
    def strStr(self, haystack: str, needle: str) -> int:
        n, m = len(haystack), len(needle)

        if m == 0:
            return 0

        for i in range(n - m + 1):  # Start index in haystack
            for j in range(m):     # Compare each character of needle
                if haystack[i + j] != needle[j]:
                    break
            else:
                return i  # Only reached if inner loop wasn't broken

        return -1

haystack = "leetcode"
needle =   "leeto"
print(Solution().strStr(haystack, needle))

# Brute-Force with Two Loops
# | Aspect               | Value                                          |
# | -------------------- | ---------------------------------------------- |
# | **Algorithm**        | Naive String Matching                          |
# | **Technique**        | Nested Loop Character Comparison               |
# | **Time Complexity**  | Worst: **O(n × m)** (n = haystack, m = needle) |
# | **Space Complexity** | **O(1)** – No extra space used                 |
