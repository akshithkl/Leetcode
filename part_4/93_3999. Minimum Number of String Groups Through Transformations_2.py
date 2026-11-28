class Solution:
    def minimumGroups(self, words):

        # Generate all cyclic rotations of a string
        def rotations(s):
            n = len(s)

            if n <= 1:
                return [s]

            ans = []

            for i in range(n):
                # Rotation starting at index i
                ans.append(s[i:] + s[:i])

            return ans

        groups = set()

        for word in words:

            # Even and odd subsequences
            even = word[::2]
            odd = word[1::2]

            # Generate every possible rotation
            even_rotations = rotations(even)
            odd_rotations = rotations(odd)

            # Find the smallest (even_rotation, odd_rotation)
            best = None

            for e in even_rotations:
                for o in odd_rotations:

                    pair = (e, o)

                    if best is None or pair < best:
                        best = pair

            groups.add(best)

        return len(groups)


words = ["ntgwz", "zwntg"]
print(Solution().minimumGroups(words))