class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def checkEqualTree(self, root):
        sums = []

        def dfs(node):
            if not node:
                return 0

            left = dfs(node.left)
            right = dfs(node.right)

            total = node.val + left + right
            sums.append(total)
            return total

        total_sum = dfs(root)

        # Total sum must be even
        if total_sum % 2 != 0:
            return False

        # Remove the whole tree sum
        sums.pop()

        return (total_sum // 2) in sums


root = TreeNode(5)
root.left = TreeNode(10)
root.right = TreeNode(10)

root.right.left = TreeNode(2)
root.right.right = TreeNode(3)

# Run the solution
sol = Solution()
print(sol.checkEqualTree(root))