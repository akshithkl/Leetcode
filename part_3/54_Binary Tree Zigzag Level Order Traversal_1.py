# ✅ TreeNode definition
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# ✅ Solution class
class Solution:
    def zigzagLevelOrder(self, root):
        if not root:
            return []

        result = []
        queue = [root]
        left_to_right = True

        while queue:
            size = len(queue)
            level = []

            for _ in range(size):
                node = queue.pop(0)   # list acting as queue

                if left_to_right:
                    level.append(node.val)
                else:
                    level.insert(0, node.val)

                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)

            result.append(level)
            left_to_right = not left_to_right

        return result


# ✅ Test in VS Code
# Building tree:
#         1
#       /   \
#      2     3
#    /   \     \
#   4     5     6

root = TreeNode(1)
root.left = TreeNode(2)
root.right = TreeNode(3)
root.left.left = TreeNode(4)
root.left.right = TreeNode(5)
root.right.right = TreeNode(6)

sol = Solution()
print(sol.zigzagLevelOrder(root))

# | **Aspect**            | **Value**                                                                |
# | --------------------- | ------------------------------------------------------------------------ |
# | **Algorithm**         | Breadth-First Search (BFS)                                               |
# | **Approach**          | Level Order Traversal with Direction Toggle                              |
# | **Technique**         | Queue and Level Tracking                                                 |
# Time: O(N)
# where N is the number of nodes in the binary tree.
# Space: O(W)
# where W is the maximum width of the binary tree.
# which in the worst case can be O(N/2) = O(N).
