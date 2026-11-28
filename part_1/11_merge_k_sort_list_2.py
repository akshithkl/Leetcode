import heapq

# Definition for linked list
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


# -------- Helper: create linked list --------
def create_linked_list(arr):
    dummy = ListNode(0)
    curr = dummy
    for num in arr:
        curr.next = ListNode(num)
        curr = curr.next
    return dummy.next


# -------- Helper: print linked list --------
def print_list(head):
    while head:
        print(head.val, end=" -> ")
        head = head.next
    print("None")


class Solution:
    def mergeKLists(self, lists):

        heap = []

        # push first node of each list
        for node in lists:
            if node:
                heapq.heappush(heap, (node.val, id(node), node))

        dummy = ListNode(0)
        curr = dummy

        # process heap
        while heap:
            val, _, node = heapq.heappop(heap)

            curr.next = node
            curr = curr.next

            if node.next:
                heapq.heappush(heap, (node.next.val, id(node.next), node.next))

        return dummy.next


# -------- INPUT --------
lists_input = [[1,4,5],[1,3,4],[2,6]]

# convert to linked lists
lists = [create_linked_list(lst) for lst in lists_input]

# merge
solution = Solution()
result = solution.mergeKLists(lists)

# print result
print_list(result)
    
    
# | Aspect               | Value                                 |
# | -------------------- | ------------------------------------- |
# | **Problem Type**     | Linked List Merging / Top-K Selection |
# | **Array Type**       | Array of Sorted Linked Lists          |
# | **Algorithm**        | Min Heap (Priority Queue)             |
# | **Approach**         | K-Way Merge                           |
# | **Technique**        | Greedy Selection using Heap           |
# | **Time Complexity**  | **O(N log K)**                        |
# | **Space Complexity** | **O(K)**                              |
