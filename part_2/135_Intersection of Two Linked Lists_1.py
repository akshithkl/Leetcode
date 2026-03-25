from typing import Optional

# Definition for singly-linked list
class ListNode:
    def __init__(self, x: int):
        self.val = x
        self.next: Optional[ListNode] = None

class Solution:
    def getIntersectionNode(self, headA: ListNode, headB: ListNode) -> Optional[ListNode]:
        if not headA or not headB:
            return None

        pA, pB = headA, headB

        # Traverse until they meet or both are None
        while pA != pB:
            pA = pA.next if pA else headB
            pB = pB.next if pB else headA

        return pA   # Either the intersection node or None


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
    # List A: 1 -> 9 -> 1 \
    #                      2 -> 4
    # List B:       3 -----/
    
    # Shared nodes
    intersect = ListNode(2)
    intersect.next = ListNode(4)

    # List A
    headA = ListNode(1)
    headA.next = ListNode(9)
    headA.next.next = ListNode(1)
    headA.next.next.next = intersect

    # List B
    headB = ListNode(3)
    headB.next = intersect

    # Print lists
    print("List A:")
    print_list(headA)
    print("List B:")
    print_list(headB)

    # Find intersection
    solution = Solution()
    node = solution.getIntersectionNode(headA, headB)

    if node:
        print(f"\nIntersection at node with value: {node.val}")
    else:
        print("\nNo intersection")




# | **Aspect**             | **Details**                                                                           |
# | ---------------------- | ------------------------------------------------------------------------------------- |
# | **Algorithm**          | Two-pointer switching                                                                 |
# | **Approach/Technique** | Linked list traversal (equalizing lengths)                                            |
# | **Time Complexity**    | **O(m + n)** (each pointer traverses both lists once)                                 |
# | **Space Complexity**   | **O(1)**                                                                              |
# | **Key Idea**           | By switching heads, both pointers traverse equal total length → guarantees alignment. |
