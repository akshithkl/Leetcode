from typing import Optional

# Definition for singly-linked list
class ListNode:
    def __init__(self, x: int):
        self.val = x
        self.next: Optional['ListNode'] = None

class Solution:
    def getIntersectionNode(self, headA: ListNode, headB: ListNode) -> Optional[ListNode]:
        seen = set()

        # Store all nodes of list A
        currA = headA
        while currA:
            seen.add(currA)
            currA = currA.next

        # Traverse list B and check if any node exists in set
        currB = headB
        while currB:
            if currB in seen:
                return currB
            currB = currB.next

        return None


# -------------------------------
# Helper functions to build lists
# -------------------------------

def print_list(head: ListNode):
    """Prints a linked list from head to end."""
    res = []
    while head:
        res.append(str(head.val))
        head = head.next
    print(" -> ".join(res))


if __name__ == "__main__":
    # Example:
    # List A: 4 -> 1 \
    #                 8 -> 4 -> 5
    # List B:     5 -> 6 -> 1 /

    # Shared part
    intersect = ListNode(8)
    intersect.next = ListNode(4)
    intersect.next.next = ListNode(5)

    # List A
    headA = ListNode(4)
    headA.next = ListNode(1)
    headA.next.next = intersect

    # List B
    headB = ListNode(5)
    headB.next = ListNode(6)
    headB.next.next = ListNode(1)
    headB.next.next.next = intersect

    # Print lists
    print("List A:")
    print_list(headA)
    print("List B:")
    print_list(headB)

    # Find intersection (hashing)
    solution = Solution()
    node = solution.getIntersectionNode(headA, headB)

    if node:
        print(f"\nIntersection at node with value: {node.val}")
    else:
        print("\nNo intersection")


# | **Approach**          | **Time** | **Space** | **Notes**                |
# | --------------------- | -------- | --------- | ------------------------ |
# | Brute Force           | O(m×n)   | O(1)      | Very slow                |
# | Hash Set              | O(m+n)   | O(m)      | Faster, but extra memory |
# | Two-pointer switching | O(m+n)   | O(1)      | 🚀 Best choice (optimal) |
