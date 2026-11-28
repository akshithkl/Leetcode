class Solution:
    def longestSubstring(self, s: str, k: int) -> int:
        ans = 0

        for target_unique in range(1, 27):
            left = right = 0
            freq = [0] * 26
            unique = 0
            count_at_least_k = 0

            while right < len(s):
                idx = ord(s[right]) - ord('a')
                if freq[idx] == 0:
                    unique += 1
                freq[idx] += 1
                if freq[idx] == k:
                    count_at_least_k += 1
                right += 1

                while unique > target_unique:
                    idx = ord(s[left]) - ord('a')
                    if freq[idx] == k:
                        count_at_least_k -= 1
                    freq[idx] -= 1
                    if freq[idx] == 0:
                        unique -= 1
                    left += 1

                if unique == target_unique and unique == count_at_least_k:
                    ans = max(ans, right - left)

        return ans

s = "aaabb"
k = 3
sol = Solution()
print(sol.longestSubstring(s, k))