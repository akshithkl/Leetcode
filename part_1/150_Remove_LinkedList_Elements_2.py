# ------------------------------------------
# Definition for singly-linked list.
# ------------------------------------------
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

# ------------------------------------------
# Solution: Remove elements using Two Pointers
# ------------------------------------------
class Solution:
    def removeElements(self, head: ListNode, val: int) -> ListNode:
        # Dummy node points to head (handles head deletion)
        dummy = ListNode(next=head)
        prev = dummy
        curr = head

        while curr:
            nxt = curr.next  # save next node

            if curr.val == val:
                prev.next = nxt  # skip current node
            else:
                prev = curr  # move prev only if current not deleted

            curr = nxt  # move to next node

        return dummy.next

# ------------------------------------------
# Helper function to build linked list
# ------------------------------------------
def build_linked_list(vals):
    head = None
    for val in reversed(vals):
        head = ListNode(val, head)
    return head

# Helper function to print linked list
def print_linked_list(head):
    vals = []
    while head:
        vals.append(head.val)
        head = head.next
    print(" -> ".join(map(str, vals)) + " -> None")

# ------------------------------------------
# Example Usage
# ------------------------------------------
vals = [1, 2, 6, 3, 4, 5, 6]
val_to_remove = 6

head = build_linked_list(vals)
print("Original list:")
print_linked_list(head)

solution = Solution()
new_head = solution.removeElements(head, val_to_remove)

print(f"\nAfter removing {val_to_remove}:")
print_linked_list(new_head)

# ------------------------------------------
# Technique: Two Pointers
# Time complexity : O(n)
# Space complexity : O(1)
# ------------------------------------------