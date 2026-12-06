# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        """
        * 題目: 給你兩個 linklist ，合併他們回傳。
        * 想法: 創建一個dummy head，curr 從dummy 開始，誰的val比較小就先接誰的，只是在接誰時候，要先記錄他的下一個nxt。T:O(N+M), S:O(1)
        最後回傳 dummy 的 next
        """

        dummy = ListNode(-1)
        curr = dummy

        while list1 and list2:
            if list1.val >= list2.val:
                curr.next = list2
                curr = list2
                list2 = list2.next
            else:
                curr.next = list1
                curr = list1
                list1 = list1.next
        if list1 == None:
            curr.next = list2
        else:
            curr.next = list1

        return dummy.next
        