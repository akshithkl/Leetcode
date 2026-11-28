from collections import deque

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def isCousins(self, root, x, y):
        x_depth = 0
        y_depth = 0
        x_p = 0
        y_p = 0

        def dfs(root, parent, depth):
            nonlocal x_depth, y_depth, y_p, x_p

            if not root:
                return 
            
            if x == root.val:
                x_depth = depth
                x_p = parent
            
            if y == root.val:
                y_depth = depth
                y_p = parent
            
            left = dfs(root.left, root.val, depth + 1)
            right = dfs(root.right, root.val, depth + 1)
            return
        
        dfs(root, -1, 0)

        if x_depth == y_depth and y_p != x_p:
            return True
        
        else:
            return False
        

root = TreeNode(1)
root.left = TreeNode(2)
root.right = TreeNode(3)
root.left.right = TreeNode(4)
root.right.right = TreeNode(5)

x = 4
y = 5

sol = Solution()
print(sol.isCousins(root, x, y))



# | Aspect               | Value                           |
# | -------------------- | ------------------------------- |
# | **Problem Type**     | Binary Tree                     |
# | **Algorithm**        | DFS                             |
# | **Approach**         | Recursive Traversal             |
# | **Technique**        | Parent & Depth Tracking         |
# | **Time Complexity**  | **O(n)**                        |
# | **Space Complexity** | **O(h)** (`h` = height of tree) |
