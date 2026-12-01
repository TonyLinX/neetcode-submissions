# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        if list1 == None:
            return list2
        elif list2 == None:
            return list1

        dummy = ListNode()
        
        if list1.val < list2.val:
            dummy.next = list1
            list1 = list1.next
        else:
            dummy.next = list2
            list2 = list2.next

        curr = dummy.next
        
        while list1 != None and list2 != None :
            if list1.val < list2.val:
                nxt = list1.next
                curr.next = list1
                curr = list1
                list1 = nxt
            else:
                nxt = list2.next
                curr.next = list2
                curr = list2
                list2 = nxt

        curr.next = list1 if list1 != None else list2


        return dummy.next