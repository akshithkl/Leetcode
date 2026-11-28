from itertools import permutations

class Solution:
    def constructArray(self, n: int, k: int):

        nums = list(range(1, n + 1))

        for perm in permutations(nums):

            diff = set()

            for i in range(len(perm) - 1):
                diff.add(abs(perm[i] - perm[i + 1]))

            if len(diff) == k:
                return list(perm)



# | Aspect               | Value                            |
# | -------------------- | -------------------------------- |
# | **Problem Type**     | Backtracking / Permutation       |
# | **Array Type**       | Permutation Array                |
# | **Algorithm**        | Generate All Permutations        |
# | **Approach**         | Check Every Possible Arrangement |
# | **Technique**        | Brute Force                      |
# | **Time Complexity**  | O(n × n!)                        |
# | **Space Complexity** | O(n!)                            |
