class Solution:
    def detectCapitalUse(self, word: str) -> bool:
        # Case 1: All uppercase
        if word.isupper():
            return True
        # Case 2: All lowercase
        if word.islower():
            return True
        # Case 3: First letter uppercase and rest lowercase
        if word[0].isupper() and word[1:].islower():
            return True
        return False
word = "USA"
print(Solution().detectCapitalUse(word))


# Approach/Technique: String Methods
# Time Complexity: O(n)
# Space Complexity: O(1)
# where n is the length of the word
