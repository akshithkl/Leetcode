from collections import defaultdict, Counter
class Solution:
    def smallestPalindrome(self, s: str) -> str:
        freq = Counter(s)

        left = []
        middle = ""

        for ch in sorted(freq):
            left.append(ch * (freq[ch] // 2))
            if freq[ch] % 2 == 1:
                middle = ch

        left = "".join(left)

        return left + middle + left[::-1]

s = "daccadf"
print(Solution().smallestPalindrome(s))

# | Aspect               | Value                                      |
# | -------------------- | ------------------------------------------ |
# | **Problem Type**     | String / Palindrome Construction           |
# | **Array Type**       | Character Frequency (Hash Map / Counter)   |
# | **Algorithm**        | Greedy                                     |
# | **Approach**         | Count frequencies, build the left half in sorted order, place the odd-frequency character (if any) in the middle, then mirror the left half to form the palindrome. |
# | **Technique**        | Frequency Counting + Greedy + Two-Pointer (Mirroring) |
# | **Time Complexity**  | O(n + k log k) (or O(n) for lowercase English letters since k ≤ 26) |
# | **Space Complexity** | O(n)                                       |