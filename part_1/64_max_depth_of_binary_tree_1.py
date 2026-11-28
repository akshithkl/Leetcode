# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def maxDepth(self, root):

        stack = [[root, 1]]

        res = 0

        while stack:

            node, depth = stack.pop()

            if node:

                res = max(res, depth)

                stack.append([node.left, depth + 1])

                stack.append([node.right, depth + 1])

        return res


# Constructing sample binary tree
#         1
#        / \
#       2   3
#      /
#     4

root = TreeNode(1)

root.left = TreeNode(2)
root.right = TreeNode(3)

root.left.left = TreeNode(4)


# Create object
sol = Solution()

# Call function
print("Maximum Depth:", sol.maxDepth(root))