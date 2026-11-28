# This amezon OA
class Node:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def Max_Width(self, root):
        first_index = {}
        ans = 0

        def dfs(node, depth, index):
            nonlocal ans

            if not node:
                return

            # First node seen at this depth
            if depth not in first_index:
                first_index[depth] = index

            # Update width of this depth
            ans = max(ans, index - first_index[depth] + 1)

            dfs(node.left, depth + 1, 2 * index)
            dfs(node.right, depth + 1, 2 * index + 1)

        dfs(root, 0, 0)
        return ans


root = Node(1)
root.left = Node(2)
root.right = Node(3)
root.left.left = Node(4)
root.left.right = Node(5)
root.right.left = Node(6)
root.right.right = Node(7)
root.left.right.left = Node(8)
root.right.right.right = Node(9)

sol = Solution()
print(sol.Max_Width(root))