# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        """
        * 題目：給定一個 Linked List，有環回傳 True，否則 False。
        * 想法：使用快慢指標，兩者從 head 開始，快指標每次走兩步，
        慢指標走一步。如果有環，快指標最終會追上慢指標，
        因此移動後若兩者指向同一個節點就回傳 True。
        如果快指標或其下一個節點為 None，回傳 False。
        * 複雜度：T: O(N)，S: O(1)。
        """
        slow, fast = head, head

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
            
            if fast == slow:
                return True
        
        return False
        
        