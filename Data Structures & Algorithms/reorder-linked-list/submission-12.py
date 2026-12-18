# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        
        slow, fast = head, head

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        
        head2 = slow.next
        slow.next = None

        prev = None
        curr = head2
        
        while curr:
            nxt = curr.next
            curr.next = prev
            prev = curr
            curr = nxt

        head2 = prev

        dummy = ListNode(-1)
        curr = dummy

        while head and head2:
            curr.next = head
            curr = head
            head = head.next
            curr.next = head2
            curr = head2
            head2 = head2.next

        if head == None:
            curr.next = head2
        else:
            curr.next = head
        
