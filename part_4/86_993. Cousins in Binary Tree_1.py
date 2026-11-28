from collections import deque

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def isCousins(self, root, x, y):
        q = deque([(root, None)])   # (node, parent)

        while q:
            size = len(q)

            x_parent = None
            y_parent = None

            for _ in range(size):
                node, parent = q.popleft()

                if node.val == x:
                    x_parent = parent

                if node.val == y:
                    y_parent = parent

                if node.left:
                    q.append((node.left, node))

                if node.right:
                    q.append((node.right, node))

            if x_parent and y_parent:
                return x_parent != y_parent

            if x_parent or y_parent:
                return False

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

# | Aspect               | Value                      |
# | -------------------- | -------------------------- |
# | **Problem Type**     | Binary Tree                |
# | **Array Type**       | N/A (Tree Traversal)       |
# | **Algorithm**        | Breadth-First Search (BFS) |
# | **Approach**         | Level Order Traversal      |
# | **Technique**        | Queue + Parent Tracking    |
# | **Time Complexity**  | **O(n)**                   |
# | **Space Complexity** | **O(n)**                   |
