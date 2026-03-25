from typing import Optional, List

# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        if not root:
            return []

        queue = [root]   # using list as queue
        result = []

        while queue:
            level_size = len(queue)

            for i in range(level_size):
                node = queue.pop(0)  # pop from front (queue behavior)

                # last node of this level -> visible from right side
                if i == level_size - 1:
                    result.append(node.val)

                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)

        return result


# -----------------------
# Example to test
# -----------------------
if __name__ == "__main__":
  

    
    root = TreeNode(1)
    root.left = TreeNode(2)
    root.right = TreeNode(3)
    root.left.right = TreeNode(4)
    root.right.left = TreeNode(5)
    root.right.right = TreeNode(6)
    root.right.right.left = TreeNode(7)
    root.right.right.right = TreeNode(8)
    root.right.right.right.left = TreeNode(9)

    sol = Solution()
    print(sol.rightSideView(root))  # Output: [1, 3, 4]

# | Part                    | Description                                      |
# | ----------------------- | ------------------------------------------------ |
# | **Algorithm**           | Breadth-First Search (BFS)                       |
# | **Technique**           | Level Order Traversal                             |
# | **Data Structure Used** | Queue (List)                                     |
# | **Time Complexity**     |  O(n)                                            |
# | **Space Complexity**    |  O(w) (w = max width of the tree)                |
# BFS to get the right side view of a binary tree