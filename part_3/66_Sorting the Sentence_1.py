class Solution:
    def sortSentence(self, s: str) -> str:
        words = s.split()
        res = [""] * len(words)

        for word in words:
            pos = int(word[-1])      # position
            actual = word[:-1]       # remove number
            res[pos - 1] = actual

        return " ".join(res)

s = "is2 sentence4 This1 a3"
sol = Solution()
print(sol.sortSentence(s))

# | **Aspect**            | **Value**                                                                |
# | --------------------- | ------------------------------------------------------------------------ |
# | **Algorithm**         | Sorting                                                                  |
# | **Approach**          | Direct Indexing Based on Extracted Position                             |
# | **Technique**         | String Manipulation and List Indexing                                    |
# | **Time Complexity**   | `O(n)` (where n is the number of words in the sentence)                  |
# | **Space Complexity**  | `O(n)` (for the output list storing sorted words)                        |
