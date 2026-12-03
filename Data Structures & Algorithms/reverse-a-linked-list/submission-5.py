# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        """
        * 題目: 倒轉給予 linklist
        * 想法: 要倒轉，就是使用一個 nxt point在下一個節點，以及 current 在目前的節點，然後 next 指向 current，然後 current 更新成
        next, next 更新成 current 的 next。 直到 next == None， 然後 head 在更新成 current
        """
        curr = head
        prev = None
        
        while curr:
            nxt = curr.next
            curr.next = prev
            prev = curr
            curr = nxt
        
        return prev
