from collections import deque

# ---------- Tree Node ----------
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# ---------- Solution ----------
class Solution:
    def constructMaximumBinaryTree(self, nums):
        if not nums:
            return None

        max_index = nums.index(max(nums))
        root = TreeNode(nums[max_index])

        root.left = self.constructMaximumBinaryTree(nums[:max_index])
        root.right = self.constructMaximumBinaryTree(nums[max_index + 1:])

        return root


# ---------- Helper: Tree → LeetCode Array ----------
def tree_to_list(root):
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

    # Remove trailing None values
    while result and result[-1] is None:
        result.pop()

    return result


# ---------- Test ----------
nums = [3, 2, 1, 6, 0, 5]
sol = Solution()
tree = sol.constructMaximumBinaryTree(nums)

print(tree_to_list(tree))


# | **Aspect**            | **Value**                                                                |
# | --------------------- | ------------------------------------------------------------------------ |  
# | **Algorithm**         | Recursive Tree Construction                                              |
# | **Approach**          | Divide and Conquer                                                       |
# | **Technique**         | Recursion with Maximum Element Finding                                   |
# Time: O(N^2)
# where N is the number of elements in the input list.
# Space: O(N)
# due to the recursion stack in the worst case (skewed tree).
