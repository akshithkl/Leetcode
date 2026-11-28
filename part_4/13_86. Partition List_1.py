from typing import Optional

# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def partition(self, head: Optional[ListNode], x: int) -> Optional[ListNode]:
        before = ListNode(0)
        after = ListNode(0)

        before_ptr = before
        after_ptr = after

        while head:
            if head.val < x:
                before_ptr.next = head
                before_ptr = before_ptr.next
            else:
                after_ptr.next = head
                after_ptr = after_ptr.next

            head = head.next

        after_ptr.next = None
        before_ptr.next = after.next
        

        return before.next


# Helper function: Convert list -> linked list
def build_linked_list(arr):
    dummy = ListNode(0)
    current = dummy
    for val in arr:
        current.next = ListNode(val)
        current = current.next
    return dummy.next


# Helper function: Print linked list
def print_linked_list(head):
    result = []
    while head:
        result.append(head.val)
        head = head.next
    print(result)


# ---- TEST ----

head = [1,4,3,2,5,2]
head = build_linked_list(head)
x = 3

sol = Solution()
new_head = sol.partition(head, x)

print_linked_list(new_head)