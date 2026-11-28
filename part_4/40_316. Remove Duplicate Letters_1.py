class Solution:
    def removeDuplicateLetters(self, s: str) -> str:
        
        count = {}

        # Count frequency
        for ch in s:
            if ch not in count:
                count[ch] = 1
            else:
                count[ch] += 1

        stack = []
        visited = set()

        for ch in s:
            count[ch] -= 1

            # Skip duplicate character
            if ch in visited:
                continue

            # Remove bigger characters if they appear later
            while stack and ch < stack[-1] and count[stack[-1]] > 0:
                removed = stack.pop()
                visited.remove(removed)

            stack.append(ch)
            visited.add(ch)

        return "".join(stack)

s = "cbacdcbc"  
sol = Solution()
print(sol.removeDuplicateLetters(s))  # Output: "abc"


# | Aspect               | Value                              |
# | -------------------- | ---------------------------------- |
# | Problem Type         | Greedy + Stack                     |
# | Array Type           | String / Character Array           |
# | Algorithm            | Monotonic Stack                    |
# | Approach             | Greedy                             |
# | Technique            | Stack + Frequency Count + Visited  |
# | Time Complexity      | O(n)                               |
# | Space Complexity     | O(1) or O(26)                      |