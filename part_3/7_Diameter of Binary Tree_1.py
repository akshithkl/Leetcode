from typing import Optional

# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        res = [0]  # To store the maximum diameter found
        
        def dfs(root):
            if not root:
                return -1   # Base case: empty node -> height = -1 (edge count)
            
            left = dfs(root.left)     # Height of left subtree
            right = dfs(root.right)   # Height of right subtree

            # Update diameter: longest path = left height + right height + 2
            res[0] = max(res[0], 2 + left + right)

            # Return height of current node
            return 1 + max(left, right)
        
        dfs(root)
        return res[0]
 
# ---------------------- Example Test ----------------------

# Create sample binary tree:
#         1
#        / \
#       2   3
#      / \
#     4   5

root = TreeNode(1)
root.left = TreeNode(2)
root.right = TreeNode(3)
root.left.left = TreeNode(4)
root.left.right = TreeNode(5)

# Run solution
sol = Solution()
print("Diameter of the binary tree:", sol.diameterOfBinaryTree(root))

#  Diameter of Binary Tree
#  tree diameter

# | Aspect               | Complexity        |
# | -------------------- | ----------------- |
# | **Time Complexity**  | O(n)              |
# | **Space Complexity** | O(h)              |
# where n is the number of nodes in the tree and h is the height of the tree.
