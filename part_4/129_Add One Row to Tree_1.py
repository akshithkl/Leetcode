
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def addOneRow(self, root, val, depth):
        # Case 1: Insert a new root
        if depth == 1:
            new_root = TreeNode(val)
            new_root.left = root
            return new_root

        def dfs(node, current_depth):
            if node is None:
                return

            # Find nodes at depth - 1
            if current_depth == depth - 1:
                old_left = node.left
                old_right = node.right

                # Create new nodes
                node.left = TreeNode(val)
                node.right = TreeNode(val)

                # Attach original subtrees
                node.left.left = old_left
                node.right.right = old_right

                return

            # Traverse left and right subtrees
            dfs(node.left, current_depth + 1)
            dfs(node.right, current_depth + 1)

        dfs(root, 1)
        return root


# Helper function to print the tree in level order
def print_tree(root):
    if root is None:
        print([])
        return

    queue = [root]
    result = []
    index = 0

    while index < len(queue):
        node = queue[index]
        index += 1

        if node is None:
            result.append(None)
            continue

        result.append(node.val)
        queue.append(node.left)
        queue.append(node.right)

    # Remove trailing None values
    while result and result[-1] is None:
        result.pop()

    print(result)


# Create the tree: [4, 2, 6]
root = TreeNode(4)
root.left = TreeNode(2)
root.right = TreeNode(6)

val = 5
depth = 2

solution = Solution()
root = solution.addOneRow(root, val, depth)

print("Tree after adding the row:")
print_tree(root)



# Aspect :	Value
# Problem Type :	Binary Tree
# Array Type  :	Not Applicable (Tree / Binary Tree)
# Algorithm :	Depth-First Search (DFS)
# Approach :	Recursive Traversal
# Technique	:  Tree Manipulation / Pointer Re-linking
# Time Complexity:	\(O(n)\)
# Space Complexity:	\(O(h)\) — recursion stack, where \(h\) is the tree height