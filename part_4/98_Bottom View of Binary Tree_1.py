from collections import deque

# Definition for a binary tree node.
class Node:
    def __init__(self, val):
        self.data = val
        self.left = None
        self.right = None

from collections import deque, defaultdict

class Solution:
    def bottomView(self, root):
        # code here
        if not root:
            return []

        q = deque([(root, 0)])
        hashMap = defaultdict(list)

        res = []

        while q:
            node, hd = q.popleft()

            # Store the first node seen at each horizontal distance
            
            hashMap[hd].append(node.data)

            if node.left:
                q.append((node.left, hd - 1))

            if node.right:
                q.append((node.right, hd + 1))

        # Traverse from leftmost HD to rightmost HD
        for hd in sorted(hashMap):
            res.append(hashMap[hd][-1])
        return res

  


root = Node(20)

root.left = Node(8)
root.right = Node(22)

root.left.left = Node(5)
root.left.right = Node(3)

root.right.left = Node(4)
root.right.right = Node(25)

root.left.right.left = Node(10)
root.left.right.right = Node(14)

root.left.right.left.left = Node(28)

sol = Solution()
print(sol.bottomView(root))