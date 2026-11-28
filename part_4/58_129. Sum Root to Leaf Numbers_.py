# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def sumNumbers(self, root) -> int:
        path = []
        total = 0
        def dfs(root):
            nonlocal total
            if not root:
                return
            
            path.append(str(root.val))

            if not root.left and not root.right:
                total += int("".join(path))

            dfs(root.left)
            dfs(root.right)

            path.pop()
            
        dfs(root)
        return total

root = TreeNode(1)
root.left = TreeNode(2)
root.right = TreeNode(3)
solution = Solution()
print(solution.sumNumbers(root))  # Output: 25 (12 + 13)