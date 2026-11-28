class Solution:
    def maxVowels(self, s: str, k: int) -> int:
        vowels = set("aeiou")

        count = 0
        res = 0

        for i in range(k):
            if s[i] in vowels:
                count += 1

        res = count

        for i in range(k, len(s)):
            if s[i - k] in vowels:
                count -= 1

            if s[i] in vowels:
                count += 1

            res = max(res, count)

        return res

# Example Usage
s = "abciiidef"
k = 3
print(Solution().maxVowels(s, k))

# | Aspect               | Value                                |
# | -------------------- | ------------------------------------ |
# | **Algorithm**        | Sliding Window                       |
# | **Technique**        | Fixed-size window with running count |
# | **Data Structure**   | Set for vowels                       |
# | **Time Complexity**  | **O(N)**                             |
# | **Space Complexity** | **O(1)**                             |
