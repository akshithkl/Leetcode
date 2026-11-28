class Solution:
    def minimumGroups(self, words) -> int:

        # Booth's Algorithm
        # Returns the lexicographically smallest cyclic rotation of a string.
        # Example:
        # "ngz" -> rotations = ["ngz", "zng", "gzn"]
        # Returns "gzn"
        def booth(s):

            # No rotation needed for empty or single-character strings
            if len(s) <= 1:
                return s

            # Duplicate the string so every rotation becomes a substring
            # Example:
            # "abcd" -> "abcdabcd"
            ss = s + s
            n = len(s)

            # i and j are two candidate starting positions
            # k is the number of matched characters so far
            i = 0
            j = 1
            k = 0

            # Compare two candidate rotations
            while i < n and j < n and k < n:

                # Characters are equal, continue comparing
                if ss[i + k] == ss[j + k]:
                    k += 1
                    continue

                # Rotation starting at i is larger
                # Discard it and move i forward
                if ss[i + k] > ss[j + k]:
                    i = i + k + 1

                    # i and j cannot point to the same rotation
                    if i <= j:
                        i = j + 1

                # Rotation starting at j is larger
                # Discard it and move j forward
                else:
                    j = j + k + 1

                    if j <= i:
                        j = i + 1

                # Restart comparison from first character
                k = 0

            # Smaller index is the lexicographically smallest rotation
            start = min(i, j)

            # Return that rotation
            return ss[start:start + n]

        # Stores unique canonical (even, odd) pairs
        groups = set()

        # Process every word
        for word in words:

            # Characters at even indices
            # Example:
            # "ntgwz" -> "ngz"
            even = word[::2]

            # Characters at odd indices
            # Example:
            # "ntgwz" -> "tw"
            odd = word[1::2]

            # Convert both into their canonical (smallest rotation) forms
            even = booth(even)
            odd = booth(odd)

            # Equivalent strings produce the same pair
            groups.add((even, odd))

        # Number of distinct canonical pairs = minimum groups
        return len(groups)


# Example
words = ["ntgwz", "zwntg"]

print(Solution().minimumGroups(words))


# | Aspect               | Value                                                         |
# | -------------------- | ------------------------------------------------------------- |
# | **Problem Type**     | String Grouping / Graph Equivalence                           |
# | **Array Type**       | Strings                                                       |
# | **Algorithm**        | Booth's Algorithm (Lexicographically Smallest Rotation) + Hash Set |
# | **Approach**         | Convert each string into a canonical form and count unique groups |
# | **Technique**        | String Manipulation, Canonical Representation, Hashing        |
# | **Time Complexity**  | O(L), where L = total length of all strings                   |
# | **Space Complexity** | O(L)                                                          |