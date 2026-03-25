from typing import Optional

# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def middleNode(self, head: Optional[ListNode]) -> Optional[ListNode]:
        slow = head  # moves one step at a time
        fast = head  # moves two steps at a time

        # When fast reaches the end, slow will be at the middle
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        return slow

# --- Test code ---
# Create linked list: 1 -> 2 -> 3 -> 4 -> 5
head = ListNode(1)
head.next = ListNode(2)
head.next.next = ListNode(3)
head.next.next.next = ListNode(4)
head.next.next.next.next = ListNode(5)

sol = Solution()
middle = sol.middleNode(head)
print("Middle node value:", middle.val)

# Algorithm Technique: Two-pointer approach (Tortoise and Hare method)
# Time Complexity: O(N) -> Traverse the list once
# Space Complexity: O(1) -> Uses only two pointers
#
# Dry Run Example:
# Input List: 1 -> 2 -> 3 -> 4 -> 5
# Step 1: slow = 1, fast = 1
# Step 2: slow = 2, fast = 3
# Step 3: slow = 3, fast = 5
# fast.next becomes None -> loop ends
# Output: Node with value 3 (middle)