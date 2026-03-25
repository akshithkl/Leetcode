class Solution:
    def numSpecialEquivGroups(self, words):
        n = len(words)
        visited = [False] * n
        groups = 0

        for i in range(n):
            if visited[i]:
                continue

            groups += 1
            visited[i] = True

            for j in range(i + 1, n):
                if not visited[j] and self.isSpecialEquivalent(words[i], words[j]):
                    visited[j] = True

        return groups

    def isSpecialEquivalent(self, a, b):
        even_a = sorted(a[0::2])
        odd_a = sorted(a[1::2])

        even_b = sorted(b[0::2])
        odd_b = sorted(b[1::2])

        return even_a == even_b and odd_a == odd_b



words = ["abcd","cdab","cbad","xyzz","zzxy","zzyx"]
sol = Solution()
print(sol.numSpecialEquivGroups(words))


# | **Aspect**           | **Value**                         |
# | -------------------- | --------------------------------- |
# | **Algorithm**        | Brute Force Pair Comparison       |
# | **Approach**         | Compare every pair of words       |
# | **Technique**        | Visited array + helper comparison |
# | **Time Complexity**  | O(n² × k log k)                   |
# | **Space Complexity** | O(n)                              |
