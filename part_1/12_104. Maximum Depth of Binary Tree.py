# Definition of TreeNode (as above)

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right



class Solution:
    def maxDepth(self, root):
        if not root:
            return 0
        
        queue = []
        queue.append(root)

        depth = 0
        
        while queue:

            for _ in range(len(queue)):

                node = queue.pop(0)

                if node.left:
                    queue.append(node.left)

                if node.right:
                    queue.append(node.right)

            depth += 1
    
        return depth

    # Constructing a sample binary tree
    #      1
    #     / \
    #    2   3
    #   /
    #  4
root = TreeNode(1)
root.left = TreeNode(2)
root.right = TreeNode(3)
root.left.left = TreeNode(4)

    # Create Solution object
solution = Solution()
    # Output maximum depth
print("Maximum Depth of Tree:", solution.maxDepth(root))