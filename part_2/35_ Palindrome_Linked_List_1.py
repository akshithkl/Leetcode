from typing import Optional

# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

# Helper: Convert list to linked list
def build_linked_list(arr):
    dummy = ListNode(0)
    current = dummy
    for val in arr:
        current.next = ListNode(val)
        current = current.next
    return dummy.next

class Solution:
    def isPalindrome(self, head: Optional[ListNode]) -> bool:
        fast = head
        slow = head

        # Step 1: Find the middle (slow)
        while fast and fast.next:
            fast = fast.next.next
            slow = slow.next

        # Step 2: Reverse the second half
        prev = None
        while slow:
            tmp = slow.next 
            slow.next = prev
            prev = slow
            slow = tmp
        

        # Step 3: Compare both halves
        left, right = head, prev
        while right:
            if left.val != right.val:
                return False
            left = left.next
            right = right.next

        return True

# Test it
if __name__ == "__main__":
    input_list = [1, 2, 2, 1]
    head = build_linked_list(input_list)
    sol = Solution()
    print("Is Palindrome:", sol.isPalindrome(head))  # Output: True
