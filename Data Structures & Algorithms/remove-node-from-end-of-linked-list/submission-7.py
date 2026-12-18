# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        curr = head
        count = 0

        while curr:
            count +=1
            curr = curr.next
        
        k = count - n

        dummy = ListNode(-1)
        dummy.next = head

        prev, curr = dummy, head

        for i in range(k):
            prev = curr
            curr = curr.next
        # remove
        
        prev.next = curr.next
        curr.next = None

        return dummy.next
        
            