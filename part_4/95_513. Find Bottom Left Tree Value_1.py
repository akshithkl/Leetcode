

from typing import Optional

# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def findBottomLeftValue(self, root: Optional[TreeNode]) -> int:
        maxDepth = -1
        res = 0

        def dfs(root, d):
            nonlocal maxDepth, res

            if not root:
                return

            # Left first
            dfs(root.left, d + 1)

            # Right second
            dfs(root.right, d + 1)

            # Process current node
            if d > maxDepth:
                maxDepth = d
                res = root.val

        dfs(root, 0)
        return res


# -------------------------
# Tree Construction
#
#          1
#        /   \
#       2     3
#      /     / \
#     4     5   6
#          /
#         7
# -------------------------

root = TreeNode(1)

root.left = TreeNode(2)
root.right = TreeNode(3)

root.left.left = TreeNode(4)

root.right.left = TreeNode(5)
root.right.right = TreeNode(6)

root.right.left.left = TreeNode(7)

# Test
sol = Solution()
print("Bottom Left Value:", sol.findBottomLeftValue(root))