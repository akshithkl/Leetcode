from typing import Optional

# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def rangeSumBST(self, root: Optional[TreeNode], low: int, high: int) -> int:
        res = 0
        def dfs(root):
            nonlocal res
            if not root:
                return 0
                    
            
            # If current node value is within the range
            if low <= root.val <= high:
                res += root.val
            
            # Go left if possible
            if root.val > low:
                 dfs(root.left)
            
            # Go right if possible
            if root.val < high:
                dfs(root.right)
            
            return res

        return dfs(root)
    


root = TreeNode(10)
root.left = TreeNode(5)
root.right = TreeNode(15)
root.left.left = TreeNode(3)
root.left.right = TreeNode(7)
root.right.right = TreeNode(18)
    
low, high = 7, 15
sol = Solution()
print(sol.rangeSumBST(root, low, high))  # Output: 32
