from typing import Optional, List
from collections import deque

# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def rangeSumBST(self, root: Optional[TreeNode], low: int, high: int) -> int:
        if not root:
            return 0
        
        total = 0
        
        if low <= root.val <= high:
            total += root.val
        
        if root.val > low:
            total += self.rangeSumBST(root.left, low, high)
        if root.val < high:
            total += self.rangeSumBST(root.right, low, high)
        
        return total

# Helper function to convert list to TreeNode
def build_tree(nodes: List[Optional[int]]) -> Optional[TreeNode]:
    if not nodes or nodes[0] is None:
        return None
    
    root = TreeNode(nodes[0])
    queue = deque([root])
    i = 1
    
    while queue and i < len(nodes):
        current = queue.popleft()
        if nodes[i] is not None:
            current.left = TreeNode(nodes[i])
            queue.append(current.left)
        i += 1
        
        if i < len(nodes) and nodes[i] is not None:
            current.right = TreeNode(nodes[i])
            queue.append(current.right)
        i += 1
    
    return root


root_list = [10,5,15,3,7,None,18]
low, high = 7, 15
    
root = build_tree(root_list)
sol = Solution()
print(sol.rangeSumBST(root, low, high))  # Output: 32

# | Aspect               | Description                                                              |
# | -------------------- | ------------------------------------------------------------------------ |
# | **Algorithm**        | Depth-First Search (DFS)                                                 |
# | **Technique**        | Recursion                                                                |
# | **Data Structure**   | Binary Search Tree (BST)                                                 |
# | **Time Complexity**  | O(N)                                                                     |
# | **Space Complexity** | O(H) auxiliary (O(N) in worst case)                                     |

# | **Use Case**         | Calculate sum of node values within a specified range in a BST           |