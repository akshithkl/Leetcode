# Definition for a binary tree node.
from typing import List, Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def pathSum(self, root: Optional[TreeNode], targetSum: int) -> List[List[int]]:
        res = []
        path = []

        def dfs(node, remain, path):
            if not node:
                return

            if not node.left and not node.right and remain == node.val:
                path.append(node.val)
                res.append(path[:])

            dfs(node.left, remain-node.val, path+[node.val])
            dfs(node.right, remain-node.val, path+[node.val])

            # path.pop()  
        dfs(root, targetSum, path)
        return res
    
# Example usage:
# Constructing a binary tree

root = TreeNode(5)
root.left = TreeNode(4) 
root.right = TreeNode(8)
root.left.left = TreeNode(11)
root.left.left.left = TreeNode(7)
root.left.left.right = TreeNode(2)
root.right.left = TreeNode(13)
root.right.right = TreeNode(4)
root.right.right.left = TreeNode(5)
root.right.right.right = TreeNode(1)
solution = Solution()
targetSum = 22
print(solution.pathSum(root, targetSum))  # Output: [[5, 4, 11, 2], [5, 8, 4, 5]]

