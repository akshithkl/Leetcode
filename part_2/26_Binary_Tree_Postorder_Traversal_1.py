from typing import Optional, List

# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val: int = 0, left: Optional['TreeNode'] = None, right: Optional['TreeNode'] = None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def postorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        if not root:
            return []

        stack = [(root, False)]
        res = []

        while stack:
            node, visited = stack.pop()
            
            if node:
                if visited:
                    res.append(node.val)
                else:
                    stack.append((node, True))
                    stack.append((node.right, False))
                    stack.append((node.left, False))

        return res

# 🔽 Sample Binary Tree:
#     1
#      \
#       2
#      /
#     3

if __name__ == "__main__":
    # Build the tree
    root = TreeNode(1)
    root.right = TreeNode(2)
    root.right.left = TreeNode(3)

    # Create solution instance and run
    sol = Solution()
    result = sol.postorderTraversal(root)
    print("Postorder Traversal:", result)  # Output: [3, 2, 1]



# | Metric               | Value                                |
# | -------------------- | ------------------------------------ |
# | **Time Complexity**  | `O(n)`                               |
# | **Space Complexity** | `O(n)` (stack + result list)         |
# | **Approach**         | Iterative using Stack + Visited Flag |
# | **Traversal Type**   | Postorder (Left → Right → Root)      |