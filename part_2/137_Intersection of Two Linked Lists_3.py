from typing import Optional

# Definition for singly-linked list
class ListNode:
    def __init__(self, x: int):
        self.val = x
        self.next: Optional[ListNode] = None

class Solution:
    def getIntersectionNode(self, headA: ListNode, headB: ListNode) -> Optional[ListNode]:
        # Brute force: for every node in list A, check all nodes in list B
        currA = headA
        while currA:
            currB = headB
            while currB:
                if currA is currB:  # Compare by reference, not value
                    return currA
                currB = currB.next
            currA = currA.next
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
    # List B:     5 -> 0 -> 1 /
    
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
    headB.next = ListNode(0)
    headB.next.next = ListNode(1)
    headB.next.next.next = intersect

    # Print lists
    print("List A:")
    print_list(headA)
    print("List B:")
    print_list(headB)

    # Find intersection (brute force)
    solution = Solution()
    node = solution.getIntersectionNode(headA, headB)

    if node:
        print(f"\nIntersection at node with value: {node.val}")
    else:
        print("\nNo intersection")



# | **Aspect**             | **Details**                                                               |
# | ---------------------- | ------------------------------------------------------------------------- |
# | **Algorithm**          | Brute force double traversal                                              |
# | **Approach/Technique** | Nested loops                                                              |
# | **Time Complexity**    | **O(m × n)** → For each of `m` nodes in list A, check `n` nodes in list B |
# | **Space Complexity**   | **O(1)** → No extra memory used                                           |
# | **Key Idea**           | Compare every node of A against every node of B                           |
