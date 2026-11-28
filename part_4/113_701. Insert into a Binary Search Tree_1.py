
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def insertIntoBST(self, root, val: int):
        if not root:
            return TreeNode(val)

        old_root = root
        def dfs(root):
            
            if root.val > val:
                if not root.left:
                    node = TreeNode(val)
                    root.left = node
                    return old_root
                else:
                    return dfs(root.left)
            
            else:
                if not root.right:
                    node = TreeNode(val)
                    root.right = node
                    return old_root
                else:
                    return dfs(root.right)
                    
        return dfs(root)
        
