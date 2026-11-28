# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


# Convert list -> linked list
def create_linked_list(arr):
    dummy = ListNode()
    current = dummy

    for num in arr:
        current.next = ListNode(num)
        current = current.next

    return dummy.next


# Print linked list
def print_linked_list(head):
    while head:
        print(head.val, end=" -> " if head.next else "")
        head = head.next
    print()


class Solution:
    def addTwoNumbers(self, l1: ListNode, l2: ListNode) -> ListNode:

        s1 = []
        s2 = []

        while l1:
            s1.append(l1.val)
            l1 = l1.next

        while l2:
            s2.append(l2.val)
            l2 = l2.next

        carry = 0
        head = None

        while s1 or s2 or carry:
            total = carry

            if s1:
                total += s1.pop()

            if s2:
                total += s2.pop()

            carry = total // 10

            node = ListNode(total % 10)
            node.next = head
            head = node

        return head


# ---------------- Driver Code ----------------

l1 = [7, 2, 4, 3]
l2 = [5, 6, 4]

head1 = create_linked_list(l1)
head2 = create_linked_list(l2)

solution = Solution()
result = solution.addTwoNumbers(head1, head2)

print("Output:")
print_linked_list(result)


# Problem Type     : Linked List
# Array Type       : Singly Linked List
# Algorithm        : Stack
# Approach         : Push all nodes into two stacks, pop digits from both
#                    stacks to add from least significant digit, maintain
#                    carry, and build the answer using head insertion.
# Technique        : Stack + Carry Simulation + Head Insertion
# Time Complexity  : O(m + n)
# Space Complexity : O(m + n)