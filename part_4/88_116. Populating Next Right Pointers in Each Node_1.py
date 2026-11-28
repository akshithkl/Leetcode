from collections import deque


# Definition for a Node.
class Node:
    def __init__(self, val=0, left=None, right=None, next=None):
        self.val = val
        self.left = left
        self.right = right
        self.next = next


class Solution:
    def connect(self, root):
        if not root:
            return None

        q = deque([root])

        while q:
            size = len(q)
            prev = None

            for _ in range(size):
                node = q.popleft()

                if prev:
                    prev.next = node
                prev = node

                if node.left:
                    q.append(node.left)
                if node.right:
                    q.append(node.right)

        return root


# Function to print next pointers level by level
def print_next(root):
    if not root:
        return

    q = deque([root])

    while q:
        size = len(q)

        for _ in range(size):
            node = q.popleft()

            if node.next:
                print(f"{node.val} -> {node.next.val}", end="   ")
            else:
                print(f"{node.val} -> None", end="   ")

            if node.left:
                q.append(node.left)
            if node.right:
                q.append(node.right)

        print()


# ---------------- Driver Code ----------------

# Construct the perfect binary tree
#
#         1
#       /   \
#      2     3
#     / \   / \
#    4   5 6   7
#

root = Node(1)
root.left = Node(2)
root.right = Node(3)
root.left.left = Node(4)
root.left.right = Node(5)
root.right.left = Node(6)
root.right.right = Node(7)

sol = Solution()
sol.connect(root)

print("Next pointers:")
print_next(root)


# | Aspect               | Value                                                                 |
# | -------------------- | --------------------------------------------------------------------- |
# | **Problem Type**     | Binary Tree                                                           |
# | **Array Type**       | Perfect Binary Tree (not an array problem)                            |
# | **Algorithm**        | Breadth-First Search (BFS) / Tree Traversal                           |
# | **Approach**         | Level Order Traversal (Queue) **or** Constant Space Pointer Traversal |
# | **Technique**        | BFS (Queue) / Next Pointer Linking                                    |
# | **Time Complexity**  | `O(n)`                                                                |
# | **Space Complexity** | `O(n)` (BFS), `O(1)` (Optimal Pointer Solution)                       |
