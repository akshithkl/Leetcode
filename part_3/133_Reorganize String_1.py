class Solution:
    def reorganizeString(self, s: str) -> str:
        # frequency array
        freq = [0] * 26
        for ch in s:
            freq[ord(ch) - ord('a')] += 1

        # find most frequent character
        max_count = 0
        letter = 0
        for i in range(26):
            if freq[i] > max_count:
                max_count = freq[i]
                letter = i

        # check if possible
        if max_count > (len(s) + 1) // 2:
            return ""

        res = [''] * len(s)

        # fill even indices with most frequent character
        idx = 0
        while freq[letter] > 0:
            res[idx] = chr(letter + ord('a'))
            idx += 2
            freq[letter] -= 1

        # fill remaining characters
        for i in range(26):
            while freq[i] > 0:
                if idx >= len(s):
                    idx = 1  # start filling odd indices
                res[idx] = chr(i + ord('a'))
                idx += 2
                freq[i] -= 1

        return "".join(res)

# s = "aab"
s = "xxxrwppk"
# s = "xxxxxppk"
sol = Solution()
print(sol.reorganizeString(s))

# | Aspect               | Value                                              |
# | -------------------- | -------------------------------------------------- |
# | **Problem Type**     | Greedy (String Rearrangement)                      |
# | **Array Type**       | String / Character Frequency Array                 |
# | **Algorithm**        | Greedy Index Placement                             |
# | **Approach**         | Fill most frequent character at even indices first |
# | **Technique**        | Frequency Counting + Even/Odd Index Filling        |
# | **Time Complexity**  | O(n)                                               |
# | **Space Complexity** | O(1) (fixed 26-size frequency array)              |