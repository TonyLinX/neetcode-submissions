# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        """
        * 題目: 給你一個單項的 linklist，把它重新排序符合[0, n-1, 1, n-2, 2, n-3, ...]。
        * 想法: 使用快慢指標找到中間的 node，然後拆分成兩個 linklist，把後半段的 linklist 倒過來，然後再將這兩個 linklist 合併。
        合併順序都是 第一個 linklist 的 node 接上 第二個linklist 的 node。 T:O(N), S:O(1)
        """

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
            nxt1 = head.next
            nxt2 = head2.next
            curr.next = head
            head.next = head2
            curr = head2
            head = nxt1
            head2 = nxt2

        if head == None:
            curr.next = head2
        else:
            curr.next = head


        
        

        
            