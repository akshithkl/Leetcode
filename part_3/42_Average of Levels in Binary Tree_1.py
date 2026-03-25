# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

from collections import deque

class Solution:
    def averageOfLevels(self, root: TreeNode):
        if not root:
            return []

        result = []
        queue = deque([root])

        while queue:
            level_sum = 0
            level_count = len(queue)
           
            for _ in range(level_count):
                node = queue.popleft()
                level_sum += node.val

                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
                
            # Format to 5 decimal places
            avg = level_sum / level_count
            result.append(float(f"{avg:.5f}"))

        return result
        




tree = TreeNode(3)
tree.left = TreeNode(9)
tree.right = TreeNode(20)
tree.right.left = TreeNode(15)
tree.right.right = TreeNode(7)
solution = Solution()
print(solution.averageOfLevels(tree))  # Output: [3.0, 14.5, 11.0]

# | Part                    | Description                                      |
# | ----------------------- | ------------------------------------------------ |
# | **Algorithm**           | Breadth-First Search (BFS)                       |
# | **Technique**           | Level Order Traversal with Running Sum           |
# | **Data Structure Used** | Queue                                            |
# | **Time Complexity**     |  O(n)                                            |
# | **Space Complexity**    |  O(m) where m is max nodes at any level         |
# BFS level order traversal to compute average at each level

