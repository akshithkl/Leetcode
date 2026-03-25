class Solution:
    def reorganizeString(self, s: str) -> str:
        used = [False] * len(s)
        result = []

        # backtracking function
        def backtrack(path):
            # if full length reached
            if len(path) == len(s):
                result.append("".join(path))
                return True

            for i in range(len(s)):
                # skip used characters
                if used[i]:
                    continue

                # avoid adjacent duplicates
                if path and path[-1] == s[i]:
                    continue

                # choose
                used[i] = True
                path.append(s[i])

                if backtrack(path):
                    return True  # stop early if found

                # undo choice
                path.pop()
                used[i] = False

            return False

        if backtrack([]):
            return result[0]
        return ""

# s = "aab"
s = "xxxrwppk"
# s = "xxxxxppk"
sol = Solution()
print(sol.reorganizeString(s))


# | Aspect               | Value                                              |
# | -------------------- | -------------------------------------------------- |
# | **Problem Type**     | Backtracking / Brute Force                         |
# | **Array Type**       | String (Permutation Generation)                    |
# | **Algorithm**        | Backtracking (Manual Permutation Building)         |
# | **Approach**         | Build string step-by-step avoiding adjacent equal chars |
# | **Technique**        | Recursion + Choose → Explore → Undo (Backtrack)    |
# | **Time Complexity**  | O(n!)                                              |
# | **Space Complexity** | O(n) recursion stack (excluding output storage)    |