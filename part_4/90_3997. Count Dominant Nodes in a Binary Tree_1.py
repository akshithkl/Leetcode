from typing import Optional

# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def countDominantNodes(self, root: Optional[TreeNode]) -> int:
        mp = {}

        def dfs(root):
            if not root:
                mp[root] = root
                return root.val

            left = float("-inf")
            right = float("-inf")

            if root.left:
                left = dfs(root.left)

            if root.right:
                right = dfs(root.right)

            mx = max(root.val, left, right)

            if mx == root.val:
                mp[root] = root
            elif mx == left:
                mp[root] = root.left
            else:
                mp[root] = root.right

            return mx

        dfs(root)

        ans = 0
        for node, nxt in mp.items():
            if node == nxt:
                ans += 1

        return ans


# --------------------------
# Create a sample tree
#
#          5
#        /   \
#       3     8
#      / \   / \
#     2   4 7   1
#
# --------------------------

root = TreeNode(5)
root.left = TreeNode(3)
root.right = TreeNode(8)

root.left.left = TreeNode(2)
root.left.right = TreeNode(4)

root.right.left = TreeNode(7)
root.right.right = TreeNode(1)

# Run the solution
sol = Solution()
print("Dominant Nodes:", sol.countDominantNodes(root))