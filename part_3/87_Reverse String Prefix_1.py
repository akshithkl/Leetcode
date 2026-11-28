class Solution:
    def reversePrefix(self, s: str, k: int) -> str:
        kPiece = s[:k]
        remaining = s[k:]
        reverse = kPiece[::-1]
        return reverse + remaining
    
s = "abcd"
k = 3
sol = Solution()
print(sol.reversePrefix(s, k))


# | **Aspect**           | **Value**                                                   |
# | -------------------- | ----------------------------------------------------------- |
# | **Algorithm**        | Prefix Reversal                                             |
# | **Approach**         | Split string into prefix and suffix                         |
# | **Technique**        | String Slicing and Reversal                                 |
# | **Time Complexity**  | `O(n)` (slicing + reversing + concatenation)                |
# | **Space Complexity** | `O(n)` (new strings created for prefix, suffix, and result) |
