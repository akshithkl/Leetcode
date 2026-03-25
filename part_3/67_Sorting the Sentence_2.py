class Solution:
    def sortSentence(self, s: str) -> str:
        words = s.split()
        n = len(words)
        result = []
        for pos in range(1, n + 1):          # positions 1 to n
            for word in words:               # scan all words
                if int(word[-1]) == pos:
                    result.append(word[:-1])
                    break

        return " ".join(result)

s = "is2 sentence4 This1 a3"
sol = Solution()
print(sol.sortSentence(s))

# Brute Force Approach
# | **Aspect**            | **Value**                                                                |
# | --------------------- | ------------------------------------------------------------------------ |
# | **Algorithm**         | Sorting                                                                  |
# | **Approach**          | Nested Loop to Find Words by Position                                   |
# | **Technique**         | String Manipulation and List Construction                                |
# | **Time Complexity**   | `O(n^2)` (where n is the number of words in the sentence)                |
# | **Space Complexity**  | `O(n)` (for the output list storing sorted words)                        |
