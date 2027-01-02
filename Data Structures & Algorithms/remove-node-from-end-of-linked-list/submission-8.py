# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        k = 0
        curr = head
        while curr:
            k += 1
            curr = curr.next
        

        dummy = ListNode(-1)
        dummy.next = head
        prev = dummy
        curr = head

        for i in range(k-n):
            prev = curr
            curr = curr.next

        prev.next = curr.next
        curr.next = None

        return dummy.next