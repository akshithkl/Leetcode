
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def getMinimumDifference(self, root) -> int:
        prev = None
        res = float('inf')

        def dfs(node):
            nonlocal prev, res
            if not node:
                return
            
            dfs(node.left)
            
            if prev:
                res = min(res, node.val - prev.val)
            prev = node
            
            dfs(node.right)

        dfs(root)
        return res

root = TreeNode(4)
root.left = TreeNode(2, TreeNode(1), TreeNode(3))
root.right = TreeNode(6)

sol = Solution()
print("Minimum absolute difference:", sol.getMinimumDifference(root))



# | Aspect              | Details                                  |
# | ------------------- | ---------------------------------------- |
# | Algorithm technique | Inorder traversal + greedy local minimum |
# | Time Complexity     | O(N)                                     |
# | Space Complexity    | O(H), recursion stack depth              |
