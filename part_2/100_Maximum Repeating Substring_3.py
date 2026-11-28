class Solution:
    def maxRepeating(self, sequence: str, word: str) -> int:
        k = 0
        temp = word
        while temp in sequence:   # keep checking if repeated word exists
            k += 1
            temp += word         # repeat word more times
        return k

sequence = "fababc"
word = "ab"
print(Solution().maxRepeating(sequence, word))



# | Aspect                  | Details                                                                                         |
# | ----------------------- | ----------------------------------------------------------------------------------------------- |
# | **Algorithm Technique** | Brute force with substring checking                                                             |
# | **Time Complexity**     | O(n \* m \* k) in worst case, where `n = len(sequence)`, `m = len(word)`, `k = max repetitions` |
# | **Space Complexity**    | O(m \* k) for building repeated word                                                            |
