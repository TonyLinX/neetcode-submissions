# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        """
        * 題目: 給你一個單項的 linklist，把它重新排序符合[0, n-1, 1, n-2, 2, n-3, ...]。
        * 想法: 從左邊開始，接到做右邊的node，由於是單向，只能從左邊正在處裡的點一路往後找到最後一個點，第一次是走 n-1次，會到最後
        一個 node，第二次是走n-3，第三次 n-5，因為每一次都會少兩個元素。總共要做 n//2 組。 整體複雜度:　T:O(N^2), S:O(1)。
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
        
        
        

        
            