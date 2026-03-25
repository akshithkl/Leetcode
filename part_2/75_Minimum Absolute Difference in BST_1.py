# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def getMinimumDifference(self, root) -> int:
        self.prev = None
        self.min_diff = float('inf')
        
        def inorder(node):
            if not node:
                return
            
            inorder(node.left)
            
            if self.prev is not None:
                self.min_diff = min(self.min_diff, node.val - self.prev)
            self.prev = node.val
            
            inorder(node.right)
        
        inorder(root)
        return self.min_diff
    
root = TreeNode(4)
root.left = TreeNode(2)
root.right = TreeNode(6)
root.left.left = TreeNode(1)
root.left.right = TreeNode(3)

    
sol = Solution()
result = sol.getMinimumDifference(root)
print("Minimum absolute difference:", result)

# | Aspect              | Details                                  |
# | ------------------- | ---------------------------------------- |
# | Algorithm technique | Inorder traversal + greedy local minimum |
# | Time Complexity     | O(N)                                     |
# | Space Complexity    | O(H), recursion stack depth              |

# Example usage:

    # Construct BST:
    #      4
    #     / \
    #    2   6
    #   / \
    #  1   3