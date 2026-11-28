# Definition for singly-linked list
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def reverseKGroup(self, head: ListNode | None, k: int) -> ListNode | None:
        arr = []

        # 1. Convert linked list to array
        while head:
            arr.append(head.val)
            head = head.next

        n = len(arr)

        # 2. Reverse every k-sized group
        for i in range(0, n, k):
            l = i
            r = i + k - 1

            while l < r and r < n:
                arr[l], arr[r] = arr[r], arr[l]
                l += 1
                r -= 1

        # 3. Rebuild linked list from array
        if not arr:
            return None

        head = ListNode(arr[0])
        cur = head

        for i in range(1, n):
            cur.next = ListNode(arr[i])
            cur = cur.next

        return head


# Create linked list from array
def create_linked_list(arr):
    if not arr:
        return None

    head = ListNode(arr[0])
    cur = head

    for i in range(1, len(arr)):
        cur.next = ListNode(arr[i])
        cur = cur.next

    return head


# Print linked list
def print_linked_list(head):
    while head:
        print(head.val, end=" -> ")
        head = head.next
    print("None")


# Main program
arr = list(map(int, input("Enter linked list values: ").split()))
k = int(input("Enter k: "))

head = create_linked_list(arr)

solution = Solution()
result = solution.reverseKGroup(head, k)

print("Result:")
print_linked_list(result)