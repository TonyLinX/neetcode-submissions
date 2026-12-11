# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        
        l = 0

        curr = head

        while curr:
            l += 1
            curr = curr.next

        target = l - n

        dummy = ListNode(-1)
        dummy.next = head
        prev, curr = dummy, head

        for i in range(0, target):
            prev = curr
            curr = curr.next

        prev.next = curr.next
        curr.next = None

        return dummy.next
            