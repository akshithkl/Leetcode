# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def averageOfLevels(self, root: TreeNode):
        if not root:
            return []

        def height(node):
            if not node:
                return 0
            return 1 + max(height(node.left), height(node.right))

        def getLevelNodes(node, level, nodes):
            if not node:
                return
            if level == 1:
                nodes.append(node.val)
            else:
                getLevelNodes(node.left, level - 1, nodes)
                getLevelNodes(node.right, level - 1, nodes)

        h = height(root)
        result = []

        # For each level, traverse the tree and collect values
        for lvl in range(1, h + 1):
            level_nodes = []
            getLevelNodes(root, lvl, level_nodes)
            avg = sum(level_nodes) / len(level_nodes)
            result.append(avg)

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
# | **Algorithm**           | Depth-First Search (DFS)                         |
# | **Technique**           | Recursive Level Traversal with Running Sum       |
# | **Data Structure Used** | Recursion                                        |
# | **Time Complexity**     |  O(n)                                            |
# | **Space Complexity**    |  O(h) where h is the height of the tree         |

# DFS level order traversal to compute average at each level