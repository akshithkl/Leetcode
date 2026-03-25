# Definition for a binary tree node
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def inorderTraversal(self, root):                 
        res = []

        def inorder(root):
            if not root:
                return

            inorder(root.left)
            res.append(root.val)
            inorder(root.right)

        inorder(root)
        return res                                                
                                                        
root = TreeNode(1)
root.right = TreeNode(2)
root.right.left = TreeNode(3)

# Run solution
sol = Solution()
result = sol.inorderTraversal(root)

print("Inorder Traversal:", result)


# | Aspect               | Value                                   |
# | -------------------- | --------------------------------------- |
# | **Problem Type**     | Tree Traversal                          |
# | **Array Type**       | Binary Tree (Non-linear Data Structure) |
# | **Algorithm**        | Depth First Search (DFS)                |
# | **Approach**         | Recursive Traversal                     |
# | **Technique**        | Left → Root → Right (Inorder)           |
# | **Time Complexity**  | O(n)                                    |
# | **Space Complexity** | O(h)  (h = height of tree)              |

# -----------------------------
# Create Binary Tree manually
# Example Tree:
#        1
#         \
#          2
#         /
#        3
# -----------------------------