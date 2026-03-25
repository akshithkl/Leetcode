from typing import Optional, List
from collections import deque

# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

# Function to build tree from array (level order)
def build_tree(values: List[Optional[int]]) -> Optional[TreeNode]:
    if not values or values[0] is None:
        return None

    root = TreeNode(values[0])
    queue = deque([root])
    i = 1

    # Level order insertion
    while queue and i < len(values):
        node = queue.popleft()
        if i < len(values) and values[i] is not None:
            node.left = TreeNode(values[i])
            queue.append(node.left)
        i += 1

        if i < len(values) and values[i] is not None:
            node.right = TreeNode(values[i])
            queue.append(node.right)
        i += 1

    return root


class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        res = [0]

        def dfs(root):
            if not root:
                return -1
            left = dfs(root.left)
            right = dfs(root.right)
            res[0] = max(res[0], 2 + left + right)
            return 1 + max(left, right)
        
        dfs(root)
        return res[0]


# ---------------------- Example Test ----------------------

# Array-based tree representation
# Example Tree:
#         1
#        / \
#       2   3
#      / \
#     4   5
values = [1, 2, 3, 4, 5]

# Build tree
root = build_tree(values)

# Run solution
sol = Solution()
print("Diameter of the binary tree:", sol.diameterOfBinaryTree(root))


# | **Aspect**            | **Value**                                                                |
# |-----------------------|--------------------------------------------------------------------------|
# | **Problem**           | Diameter of Binary Tree                                                  |
# | **Algorithm**         | Depth-First Search (DFS)                                                 |
# | **Approach**          | Post-order Traversal                                                     |
# | **Technique**         | Recursive Tree Traversal                                                 |
# | **Time Complexity**    | O(N) where N is the number of nodes in the tree                         |
# | **Space Complexity**   | O(H) where H is the height of the tree (due to recursion stack)         |
