class Solution:
    def halvesAreAlike(self, s: str) -> bool:
        vowels = set("aeiouAEIOU")
        n = len(s)
        half = n // 2

        count_a = 0
        count_b = 0

        for i in range(half):
            if s[i] in vowels:       # First half
                count_a += 1
            if s[i + half] in vowels: # Second half
                count_b += 1

        return count_a == count_b

s = "book"
print(Solution().halvesAreAlike(s))

# | Aspect               | Value                                |
# | -------------------- | ------------------------------------ |
# | **Algorithm type**   | Counting via linear scan             |
# | **Technique**        | Iteration + constant-time set lookup |
# | **Time Complexity**  | O(n)                                 |
# | **Space Complexity** | O(1)                                 |
