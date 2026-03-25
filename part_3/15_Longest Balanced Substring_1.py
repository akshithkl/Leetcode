class Solution:
    def longestBalanced(self, s: str) -> int:
        n = len(s)
        ans = 0
    
        for i in range(n):
            freq = [0] * 26  # frequency of a-z
            for j in range(i, n):
                freq[ord(s[j]) - ord('a')] += 1
    
                # get all non-zero frequencies
                counts = []
                for f in freq:
                    if f > 0:
                        counts.append(f)

    
                # check if balanced
                if len(set(counts)) == 1:
                    ans = max(ans, j - i + 1)
    
        return ans


# s = "abbac"
s = "zzabccy"
sol = Solution()
print(sol.longestBalanced(s))  # Output: 4 ("abba" or "bbac")

# Time: O(n^2 * 26) — two nested loops and frequency check
# Space: O(26) — frequency array for a-z

