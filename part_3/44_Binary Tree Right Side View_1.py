
# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

from collections import deque

class Solution:
    def rightSideView(self, root: TreeNode):
        if not root:
            return []

        queue = deque([root])
        result = []

        while queue:
            level_size = len(queue)
            for i in range(level_size):
                node = queue.popleft()

                # If this is the last node in the level → rightmost view
                if i == level_size - 1:
                    result.append(node.val)

                # Add children to queue
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)

        return result


# Create the tree
# root = TreeNode(1)
# root.left = TreeNode(2)
# root.right = TreeNode(3)
# root.left.right = TreeNode(5)
# root.right.right = TreeNode(4)


s = Solution()
root = TreeNode(1)
root.left = TreeNode(2)
root.right = TreeNode(3)
root.left.left = TreeNode(4)
root.left.right = TreeNode(5)
root.right.left = TreeNode(6)

# Create solution object
solution = Solution()
print(solution.rightSideView(root))
# Output: [1, 3, 4]

# | Part                    | Description                                      |
# | ----------------------- | ------------------------------------------------ |
# | **Algorithm**           | Breadth-First Search (BFS)                       |
# | **Technique**           | Level Order Traversal with Rightmost Node Capture|
# | **Data Structure Used** | Queue                                            |
# | **Time Complexity**     |  O(n)                                            |
# | **Space Complexity**    |  O(m) where m is max nodes at any level         |

# BFS level order traversal to capture right side view
