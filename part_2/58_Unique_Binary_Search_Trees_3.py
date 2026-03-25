class Solution:
    def numTrees(self, n: int) -> int:
        def count_trees(nodes):
            if nodes <= 1:
                return 1

            total = 0
            for root in range(1, nodes + 1):
                left = root - 1
                right = nodes - root
                total += count_trees(left) * count_trees(right)

            return total

        return count_trees(n)

n = 3
print(Solution().numTrees(n))

# | Complexity Type | Value    | Notes                                           |
# | --------------- | -------- | ----------------------------------------------- |
# | **Time**        | `O(2^n)` | Exponential growth due to repeated subproblems. |
# | **Space**       | `O(n)`   | Due to recursion stack depth.                   |
