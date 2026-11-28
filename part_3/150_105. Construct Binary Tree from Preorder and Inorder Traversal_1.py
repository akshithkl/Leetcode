from typing import List, Optional
from collections import deque


# ---------- Tree Node Definition ----------
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# ---------- Solution ----------
class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:

        # hashmap for inorder index lookup (O(1))
        inorder_map = {value: i for i, value in enumerate(inorder)}

        self.pre_index = 0

        def helper(left, right):
            if left > right: 
                return None

    
            root_val = preorder[self.pre_index]
            self.pre_index += 1

            root = TreeNode(root_val)

            # split position in inorder
            mid = inorder_map[root_val]

            # build subtrees
            root.left = helper(left, mid - 1)
            root.right = helper(mid + 1, right)

            return root   
        
        return helper(0, len(inorder) - 1) 
    
# ---------- Convert Tree to LeetCode Output Format ----------
def serialize(root: Optional[TreeNode]):
    if not root:
        return []

    result = []
    queue = deque([root])

    while queue:
        node = queue.popleft()

        if node:
            result.append(node.val)
            queue.append(node.left)
            queue.append(node.right)
        else:
            result.append(None)

    # remove trailing nulls
    while result and result[-1] is None:
        result.pop()

    return result



preorder = [3, 9, 20, 15, 7]
inorder = [9, 3, 15, 20, 7]

sol = Solution()
root = sol.buildTree(preorder, inorder)
print(serialize(root))

# | Aspect               | Value                                         |
# | -------------------- | --------------------------------------------- |
# | **Problem Type**     | Tree Construction                            |
# | **Tree Type**       | Binary Tree                                  |
# | **Algorithm**        | Recursive Tree Building                      |
# | **Approach**         | Use preorder for root and inorder for subtree boundaries |
# | **Technique**        | Hashmap for Inorder Index + Recursive DFS     |
# | **Time Complexity**  | **O(n)**                                      |
# | **Space Complexity** | **O(n)** (due to recursion and hashmap)       |