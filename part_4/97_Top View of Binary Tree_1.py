from collections import deque

# Definition for a binary tree node.
class Node:
    def __init__(self, val):
        self.data = val
        self.left = None
        self.right = None


class Solution:
    def topView(self, root):

        if not root:
            return []

        q = deque([(root, 0)])
        hashMap = {}
        res = []

        while q:
            node, hd = q.popleft()

            # Store the first node seen at each horizontal distance
            if hd not in hashMap:
                hashMap[hd] = node.data

            if node.left:
                q.append((node.left, hd - 1))

            if node.right:
                q.append((node.right, hd + 1))

        # Traverse from leftmost HD to rightmost HD
        for hd in sorted(hashMap):
            res.append(hashMap[hd])

        return res


# -----------------------------
# Create Binary Tree
#
#          1
#        /   \
#       2     3
#      / \   / \
#     4   5 6   7
#
# -----------------------------

root = Node(1)

root.left = Node(2)
root.right = Node(3)

root.left.left = Node(4)
root.left.right = Node(5)

root.right.left = Node(6)
root.right.right = Node(7)

sol = Solution()
print("Top View:", sol.topView(root))