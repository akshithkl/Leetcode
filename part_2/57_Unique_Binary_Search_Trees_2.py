class Solution:
    def numTrees(self, n: int) -> int:
        memo = {}

        def count_trees(nodes):
            if nodes <= 1:
                return 1
            if nodes in memo:
                return memo[nodes]

            total = 0
            for root in range(1, nodes + 1):
                left = root - 1
                right = nodes - root
                total += count_trees(left) * count_trees(right)

            memo[nodes] = total
            return total

        return count_trees(n)

n = 3
print(Solution().numTrees(n))

# | Aspect               | Value                        |
# | -------------------- | ---------------------------- |
# | **Approach**         | Top-down Dynamic Programming |
# | **Technique**        | Recursion + Memoization      |
# | **Algorithm**        | Catalan Number Computation   |
# | **Time Complexity**  | `O(n^2)`                     |
# | **Space Complexity** | `O(n)`                       |


# numTrees(3) → root = 1, 2, 3
#              ├── root = 1: numTrees(0) * numTrees(2)
#              ├── root = 2: numTrees(1) * numTrees(1)
#              └── root = 3: numTrees(2) * numTrees(0)
