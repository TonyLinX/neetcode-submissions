# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        """
        * 給你一個linklist以及第n個元素，刪掉從屁股數來第n個元素。
        * 想法: 我們需要一個 count， 紀錄下一個如果是目標元素，然後直接讓上一個元素接到下下個元素就好了。但是刪掉頭，會跟刪掉中間的
        不同，所以我們從一個 dummy 開始的話，就可以用共通解法了。 複雜度:T:O(N), S:O(1)
        """

        count = 0
        temp = head
        while temp:
            temp = temp.next
            count += 1
        index = count - n
        print(count, index)

        dummy = ListNode(-1)
        dummy.next = head
        prev = dummy
        curr = prev.next
        
        for i in range(index):
            prev = curr
            curr = curr.next
        
        prev.next = curr.next
        curr.next = None

        return dummy.next
        
        

        