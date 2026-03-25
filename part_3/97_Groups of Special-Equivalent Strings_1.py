class Solution:
    def numSpecialEquivGroups(self, words):
        seen = set()

        for word in words:
            even = ''.join(sorted(word[0::2]))   # even index chars
            odd = ''.join(sorted(word[1::2]))    # odd index chars
            seen.add((even, odd))                # unique signature

        return len(seen)

words = ["abcd","cdab","cbad","xyzz","zzxy","zzyx"]
sol = Solution()
print(sol.numSpecialEquivGroups(words))

# | **Aspect**           | **Value**                                            |
# | -------------------- | ---------------------------------------------------- |
# | **Algorithm**        | Hashing with Sorting                                 |
# | **Approach**         | Create a unique signature for each word based on sorted even and odd indexed characters |
# | **Technique**        | String Manipulation + Hashing                        |
# | **Time Complexity**  | `O(n * m log m)` where `n` is the number of words and `m` is the length of the longest word (due to sorting) |
# | **Space Complexity** | `O(n)` (for the set storing unique signatures)
