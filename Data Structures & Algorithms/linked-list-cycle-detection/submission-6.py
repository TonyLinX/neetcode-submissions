# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        """
        * 題目: 給你一個 linklist，如果有環回傳 true。
        * 想法: 有環所以會回來，可以使用快慢指標，如果有環，快指標會回來，追上慢指標，只要遇到曼指標就代表有環。 
        複雜度就 T:O(N), S:O(1)。
        """
        slow, fast = head, head

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
            
            if fast == slow:
                return True
        
        return False
        
        