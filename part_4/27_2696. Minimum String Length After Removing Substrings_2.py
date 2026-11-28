class Solution:
    def minLength(self, s: str) -> int:
        prev = ""

        while prev != s:
            prev = s
            s = s.replace("AB", "")
            s = s.replace("CD", "")

        return len(s)
    
s = "ABFCACDB"
solution = Solution()
print(solution.minLength(s))

#  Brute Force Approach: Iteratively replace "AB" and "CD" until no more replacements can be made.
# | Aspect               | Value                                      |
# | -------------------- | ------------------------------------------ |
# | Problem Type         | String + Iterative Replacement             |
# | Array Type           | Character Array (String)                   |
# | Algorithm            | Iterative String Replacement               |
# | Approach             | Replace Substrings until No More Changes   |
# | Technique            | String Replacement (Built-in)              |
# | Time Complexity      | O(n^2) (worst case, repeated replacements)
# | Space Complexity     | O(n) (for the new string after replacements) |