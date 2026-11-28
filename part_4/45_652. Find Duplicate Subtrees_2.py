class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def findDuplicateSubtrees(self, root):
        count = {}
        ans = []

        def dfs(node):
            if not node:
                return "#"

            left = dfs(node.left)
            right = dfs(node.right)

            serial =  left + "," + right + "," + str(node.val)

            if serial not in count:
                count[serial] = 1
            else:
                count[serial] += 1

            if count[serial] == 2:
                ans.append(node)

            return serial

        dfs(root)
        return ans


def subtree_to_list(root):
    if not root:
        return []

    result = [root.val]

    if root.left:
        result.extend(subtree_to_list(root.left))

    if root.right:
        result.extend(subtree_to_list(root.right))

    return result


# Example Tree
root = TreeNode(1)

root.left = TreeNode(2)
root.right = TreeNode(3)

root.left.left = TreeNode(4)

root.right.left = TreeNode(2)
root.right.right = TreeNode(4)

root.right.left.left = TreeNode(4)

# Find duplicates
sol = Solution()
duplicates = sol.findDuplicateSubtrees(root)

ans = []
for node in duplicates:
    ans.append(subtree_to_list(node))

print(ans)

# | Aspect               | Value                                               |
# | -------------------- | --------------------------------------------------- |
# | **Problem Type**     | Tree                                                |
# | **Tree Type**        | Binary Tree                                         |
# | **Algorithm**        | DFS + HashMap                                       |
# | **Approach**         | Subtree Serialization                               |
# | **Technique**        | Preorder Traversal + Recursion + Frequency Counting |
# | **Time Complexity**  | O(N²) worst case                                    |
# | **Space Complexity** | O(N)                                                |
