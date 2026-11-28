# Definition for a binary tree node
class TreeNode:
    def __init__(self, x):
        self.val = x
        self.left = None
        self.right = None


class Solution:
    def lowestCommonAncestor(self, root, p, q):

        def dfs(node):
            if not node:
                return None

            if node == p or node == q:
                return node

            left = dfs(node.left)
            right = dfs(node.right)

            if left and right:
                return node

            if left:
                return left
            else:
                return right

        return dfs(root)


# -------------------------
# Create the binary tree
# -------------------------

#        3
#       / \
#      5   1
#     / \ / \
#    6  2 0  8
#      / \
#     7   4

root = TreeNode(3)

root.left = TreeNode(5)
root.right = TreeNode(1)

root.left.left = TreeNode(6)
root.left.right = TreeNode(2)

root.right.left = TreeNode(0)
root.right.right = TreeNode(8)

root.left.right.left = TreeNode(7)
root.left.right.right = TreeNode(4)


# p = 5, q = 4
p = root.left
q = root.left.right.right


# Find LCA
solution = Solution()
answer = solution.lowestCommonAncestor(root, p, q)

print("LCA:", answer.val)