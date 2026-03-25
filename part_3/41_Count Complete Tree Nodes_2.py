from collections import deque

# Definition for a binary tree node
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def countNodes(self, root: TreeNode) -> int:
        if not root:
            return 0

        queue = deque([root])
        count = 0

        while queue:
            node = queue.popleft()
            count += 1
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)

        return count


# Example tree:
#         1
#        / \
#       2   3
#      / \  /
#     4  5 6

root = TreeNode(1)
root.left = TreeNode(2)
root.right = TreeNode(3)
root.left.left = TreeNode(4)
root.left.right = TreeNode(5)
root.right.left = TreeNode(6)

sol = Solution()
print("Number of nodes (Brute Force BFS):", sol.countNodes(root))

# | Part                    | Description                                      |
# | ----------------------- | ------------------------------------------------ |
# | **Algorithm**           | Brute Force BFS                                  |
# | **Technique**           | Level Order Traversal                            |
# | **Data Structure Used** | Queue                                            |
# | **Time Complexity**     |  O(n)                                            |
# | **Space Complexity**    |  O(n)                                            |

# Brute force level order traversal to count nodes

