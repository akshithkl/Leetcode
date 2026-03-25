# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def countNodes(self, root: TreeNode) -> int:
        if not root:
            return 0

        def leftHeight(node):
            h = 0
            while node:
                h += 1
                node = node.left
            return h

        def rightHeight(node):
            h = 0
            while node:
                h += 1
                node = node.right
            return h

        lh = leftHeight(root)
        rh = rightHeight(root)

        # If left and right heights are same => perfect complete subtree
        if lh == rh:
            return ( 2 ** lh) - 1  # 2^h - 1
        else:
            # Otherwise, recursively count left + right + current node
            return 1 + self.countNodes(root.left) + self.countNodes(root.right)


# Example tree for testing:
#         1
#        / \
#       2   3
#      / \  /
#     4  5 6

root = TreeNode(1)
root.left = TreeNode(2)
root.right = TreeNode(3)
root.left.left = TreeNode(4)
root.left.right = TreeNode(5)
root.right.left = TreeNode(6)

sol = Solution()
print("Number of nodes in complete tree:", sol.countNodes(root))


# | Part                    | Description                                      |
# | ----------------------- | ------------------------------------------------ |
# | **Algorithm**           | Recursive Counting with Height Optimization      |
# | **Technique**           | Height Calculation for Complete Subtrees         |
# | **Data Structure Used** | Binary Tree                                      |
# | **Time Complexity**     |  O(log^2 n)                                      |
# | **Space Complexity**    |  O(log n)                                        |
# Efficient counting using properties of complete binary trees