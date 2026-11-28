from collections import defaultdict

class Solution:
    def uniqueLetterString(self, s: str) -> int:
        pos = defaultdict(list)

        # Store all positions of each character
        for i, ch in enumerate(s):
            pos[ch].append(i)

        ans = 0
        n = len(s)

        # Calculate contribution for each occurrence
        for indices in pos.values():
            indices = [-1] + indices + [n]

            for i in range(1, len(indices) - 1):
                left = indices[i] - indices[i - 1]
                right = indices[i + 1] - indices[i]
                ans += left * right

        return ans

# s = "ABC"
# s = "ABAC"
s = "LEET"
print(Solution().uniqueLetterString(s))

# | Aspect               | Value                                              |
# | -------------------- | -------------------------------------------------- |
# | **Problem Type**     | String, Counting                                   |
# | **Array Type**       | String (Character Array)                           |
# | **Algorithm**        | Contribution Counting Algorithm                    |
# | **Approach**         | Previous & Next Occurrence Tracking                |
# | **Technique**        | Contribution Technique + Hash Map (Index Tracking) |
# | **Time Complexity**  | **O(n)**                                           |
# | **Space Complexity** | **O(n)**                                           |
