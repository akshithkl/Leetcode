# Definition of TreeNode (as above)
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


from typing import Optional
class Solution:
    def minDepth(self, root: Optional[TreeNode]) -> int:
        if not root:
            return 0
        queue = []
        depth = 1
        queue.append((root, depth))
        while queue:
            curr, d = queue.pop(0)
            if curr.left is None and curr.right is None:
                return d
            if curr.left:
                queue.append((curr.left, d+1))
            if curr.right:
                queue.append((curr.right, d+1))
        return depth

    # Constructing a sample binary tree
    #      1
    #     / \
    #    2   3      here the minimum depth is 2 (1 -> 3)
    #   /
    #  4
root = TreeNode(1)
root.left = TreeNode(2)
root.right = TreeNode(3)
root.left.left = TreeNode(4)

    # Create Solution object
solution = Solution()
    # Output minimum depth
print("Minimum Depth of Tree:", solution.minDepth(root))


# | Aspect                  | Value                                     |
# | ----------------------- | ----------------------------------------- |
# | **Problem Type**        | Tree Traversal                            |
# | **Data Structure Type** | Binary Tree                               |
# | **Algorithm**           | Breadth-First Search (BFS)                |
# | **Approach**            | Level Order Traversal                     |
# | **Technique**           | Queue + Early Stop (First Leaf Detection) |
# | **Time Complexity**     | **O(N)**                                  |
# | **Space Complexity**    | **O(N)**                                  |
