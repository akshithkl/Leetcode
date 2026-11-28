from collections import deque

# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

# Solution class without type hints
class Solution:
    def diameterOfBinaryTree(self, root):
        diameter = 0

        def dfs(node):
            nonlocal diameter

            if node is None:
                return 0

            left = dfs(node.left)
            right = dfs(node.right)

            # Diameter passing through this node
            diameter = max(diameter, left + right)

            # Return height to parent
            return 1 + max(left, right)

        dfs(root)

        return diameter 
        

# Helper to build tree from list (level order)
def build_tree(nodes):
    if not nodes or nodes[0] is None:
        return None
    root = TreeNode(nodes[0])
    queue = deque([root])
    i = 1
    while queue and i < len(nodes):
        current = queue.popleft()
        if nodes[i] is not None:
            current.left = TreeNode(nodes[i])
            queue.append(current.left)
        i += 1
        if i < len(nodes) and nodes[i] is not None:
            current.right = TreeNode(nodes[i])
            queue.append(current.right)
        i += 1
    return root


input_list = [1, 2, 3, 4, 5]
tree_root = build_tree(input_list)
sol = Solution()
print("Diameter of Binary Tree:", sol.diameterOfBinaryTree(tree_root))  # Output: 3


# | Metric               | Value                     |
# | -------------------- | ------------------------- |
# | **Algorithm**        | DFS (Post-order)          |
# | **Technique**        | Recursion, Tree Traversal |
# | **Time Complexity**  | O(n)                      |
# | **Space Complexity** | O(h) → O(n) worst         |
