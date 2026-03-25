# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def insertionSortList(self, head: ListNode) -> ListNode:
        if not head or not head.next:
            return head

        # Dummy node to handle insertions at the head
        dummy = ListNode(0)
        dummy.next = head
        prev = head
        cur = head.next

        while cur:
            if cur.val >= prev.val:
                # Already in correct position
                prev = cur
                cur = cur.next
                continue

            # Find position to insert
            temp = dummy
            while temp.next and cur.val > temp.next.val:
                temp = temp.next

            # Re-link pointers to insert cur at correct position
            prev.next = cur.next
            cur.next = temp.next
            temp.next = cur
            cur = prev.next

        return dummy.next


# ------------------ Helper Functions ------------------

# Convert list to linked list
def create_linked_list(values):
    dummy = ListNode(0)
    current = dummy
    for v in values:
        current.next = ListNode(v)
        current = current.next
    return dummy.next

# Convert linked list back to Python list
def linked_list_to_list(head):
    result = []
    while head:
        result.append(head.val)
        head = head.next
    return result


# ------------------ Main Code ------------------

if __name__ == "__main__":
    # Example input
    values = [4, 2, 1, 3]
    head = create_linked_list(values)

    print("Original List:", values)

    # Sort using insertion sort
    solution = Solution()
    sorted_head = solution.insertionSortList(head)

    # Convert back to Python list for output
    print("Sorted List:", linked_list_to_list(sorted_head))

# | Aspect               | Explanation                                                              |
# | -------------------- | ------------------------------------------------------------------------ |
# | **Algorithm**        | Insertion Sort (adapted for singly linked list)                          |
# | **Approach**         | Iterative, in-place pointer manipulation (dummy node + two pointers)     |
# | **Best Case Time**   | **O(n)** (already sorted list, only one comparison per element)          |
# | **Average Time**     | **O(n²)** (each element may require scanning half of sorted list)        |
# | **Worst Case Time**  | **O(n²)** (reverse sorted list, each insertion scans entire sorted part) |
# | **Space Complexity** | **O(1)** (in-place, uses only pointers and one dummy node)               |
