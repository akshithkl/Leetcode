from collections import deque

# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def sumOfLeftLeaves(self, root) -> int:
        if not root:
            return 0
        
        total = 0
        if root.left:
            if not root.left.left and not root.left.right:
                total += root.left.val
            else:
                total += self.sumOfLeftLeaves(root.left)

        total += self.sumOfLeftLeaves(root.right)

        return total

# Helper function to build a binary tree from a list
def build_tree(values):
    if not values or values[0] is None:
        return None

    root = TreeNode(values[0])
    queue = deque([root])
    index = 1

    while queue and index < len(values):
        node = queue.popleft()

        # Left child
        if index < len(values) and values[index] is not None:
            node.left = TreeNode(values[index])
            queue.append(node.left)
        index += 1

        # Right child
        if index < len(values) and values[index] is not None:
            node.right = TreeNode(values[index])
            queue.append(node.right)
        index += 1

    return root

# Input
tree_list = [3, 9, 20, None, None, 15, 7]
root = build_tree(tree_list)

# Call the function
sol = Solution()
print("Sum of left leaves:", sol.sumOfLeftLeaves(root))


# | Component             | Description                    |
# | --------------------- | ------------------------------ |
# | **Algorithm**         | Depth-First Search (DFS)       |
# | **Technique**         | Recursion + Tree Traversal     |
# | **Time Complexity**   | O(n)                           |
# | **Space Complexity**  | O(h), where h = height of tree |
# | **Type of Traversal** | Pre-order style DFS            |
