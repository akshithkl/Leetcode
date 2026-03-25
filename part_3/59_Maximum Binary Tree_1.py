from collections import deque

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def constructMaximumBinaryTree(self, nums):
        stack = []

        for num in nums:
            curr = TreeNode(num)

            while stack and stack[-1].val < num:
                curr.left = stack.pop()

            if stack:
                stack[-1].right = curr

            stack.append(curr)

        return stack[0]


# -------- Convert Tree to LeetCode Array Format --------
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


# -------- Test --------
nums = [3, 2, 1, 6, 0, 5]
root = Solution().constructMaximumBinaryTree(nums)

print(tree_to_list(root))



# | **Aspect**            | **Value**                                                                |
# | --------------------- | ------------------------------------------------------------------------ |
# | **Algorithm**         | Monotonic Stack                                                         |
# | **Approach**          | Iterative Tree Construction                                             |
# | **Technique**         | Stack-Based Parent-Child Linking                                        |
# Time: O(N)
# where N is the number of elements in the input list.
# Space: O(N)
