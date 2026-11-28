from typing import Optional, List
from collections import deque

# TreeNode definition
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

# Function to build tree from level-order list
def buildTree(level: List[Optional[int]]) -> Optional[TreeNode]:
    if not level or level[0] is None:
        return None

    root = TreeNode(level[0])
    queue = deque([root])
    i = 1

    while queue and i < len(level):
        node = queue.popleft()
        if i < len(level) and level[i] is not None:
            node.left = TreeNode(level[i])
            queue.append(node.left)
        i += 1
        if i < len(level) and level[i] is not None:
            node.right = TreeNode(level[i])
            queue.append(node.right)
        i += 1

    return root

# Solution class
class Solution:
    def mergeTrees(self, root1: Optional[TreeNode], root2: Optional[TreeNode]) -> Optional[TreeNode]:
        if not root1 and not root2:
            return None

        if root1:
            v1 = root1.val
        else:
            v1 = 0

        if root2:
            v2 = root2.val
        else:
            v2 = 0

        root = TreeNode(v1 + v2)

        if root1:
            left1 = root1.left
            right1 = root1.right
        else:
            left1 = None
            right1 = None

        if root2:
            left2 = root2.left
            right2 = root2.right
        else:
            left2 = None
            right2 = None

        root.left = self.mergeTrees(left1, left2)
        root.right = self.mergeTrees(right1, right2)

        return root

# Inorder traversal for printing
def printInOrder(root: Optional[TreeNode]):
    if not root:
        return
    printInOrder(root.left)
    print(root.val, end=" ")
    printInOrder(root.right)

# Test Input
root1_list = [1, 3, 2, 5]
root2_list = [2, 1, 3, None, 4, None, 7]

# Build trees
root1 = buildTree(root1_list)
root2 = buildTree(root2_list)

# Merge and print
solution = Solution()
merged = solution.mergeTrees(root1, root2)

print("Inorder traversal of merged tree:")
printInOrder(merged)



# | **Aspect**           | **Value**                                                                     |
# | -------------------- | ----------------------------------------------------------------------------- |
# | **Algorithm**        | Recursive Tree Traversal                                                      |
# | **Approach**         | Top-Down Recursive Merge                                                      |
# | **Technique**        | Depth-First Search (DFS) – Preorder style                                     |
# | **Time Complexity**  | `O(min(n1, n2))` where `n1` and `n2` are the number of nodes in root1, root2  |
# | **Space Complexity** | `O(min(h1, h2))` due to recursion stack, where `h1` and `h2` are tree heights |
# | **Problem Type**     | Binary Tree Construction / Manipulation                                       |
# | **In-place?**        | No, creates a **new** merged tree                                             |
# | **Optimizable?**     | Tail recursion optimization (but Python does not support it natively)         |
