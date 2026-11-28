class Solution:
    def capitalizeTitle(self, title: str) -> str:
        words = title.split()
        # words = list(title)
        result = []

        for word in words:
            if len(word) <= 2:
                result.append(word.lower())
            else:
                result.append(word[0].upper() + word[1:].lower())

        return " ".join(result)

title = "capiTalIze tHe titLe"
sol = Solution()
print(sol.capitalizeTitle(title))  # Output: "Capitalize The Title"

# | Item                 | Description                |
# | -------------------- | -------------------------- |
# | **Algorithm**        | String processing          |
# | **Approach**         | Split → Transform → Join   |
# | **Technique**        | Conditional capitalization |
# | **Time Complexity**  | O(n)                       |
# | **Space Complexity** | O(n)                       |
