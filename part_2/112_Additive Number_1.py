class Solution:
    def isAdditiveNumber(self, num):
        n = len(num)

        def backtrack(start, path):
            # If we reached the end and have at least 3 numbers, it's valid
            if start == n and len(path) >= 3:
                return True

            # Try all possible splits starting from index "start"
            for end in range(start + 1, n + 1):
                # avoid leading zero numbers like "01"
                if num[start] == "0" and end > start + 1:
                    break

                val = int(num[start:end])

                # If path has >= 2, check additive property
                if len(path) >= 2 and val != path[-1] + path[-2]:
                    # If val > sum, no need to try longer substring (they only get bigger)
                    if val > path[-1] + path[-2]:
                        break
                    continue

                # choose val and recurse
                if backtrack(end, path + [val]):
                    return True

            return False

        return backtrack(0, [])

num = "112358"
print(Solution().isAdditiveNumber(num))

# | Metric             | Value                                    |
# | ------------------ | ---------------------------------------- |
# | Algorithm Approach | Brute-force search + Backtracking (DFS)  |
# | Technique          | Recursive string splitting + sum check   |
# | Time Complexity    | O(n³)                                    |
# | Space Complexity   | O(n)   (recursion stack + path storage)  |
