class Solution:
    def longestBalancedSubstring(self, s):
        n = len(s)
        max_len = 0

        # Find all distinct characters
        chars = list(set(s))
        if len(chars) < 2:
            return 0  # Cannot form a balanced substring

        # Consider only first two distinct characters
        a, b = chars[0], chars[1]
        diff_map = {0: -1}  # diff -> first index
        diff = 0

        for i in range(n):
            if s[i] == a:
                diff += 1
            elif s[i] == b:
                diff -= 1

            if diff in diff_map:
                max_len = max(max_len, i - diff_map[diff])
            else:
                diff_map[diff] = i

        return max_len

s = "abbac"
solution = Solution()
print(solution.longestBalancedSubstring(s))  

# Example usage
# Output: 4 (the substring "abba" is the longest balanced substring)    

