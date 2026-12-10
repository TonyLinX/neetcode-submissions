# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        n = len(lists)
        if n == 0:
            return None

        def dfs(left: int, right: int) -> Optional[ListNode]:
            if left > right:
                return None

            if left == right:
                return lists[left]

            mid = (left + right) // 2

            l1 = dfs(left, mid)
            l2 = dfs(mid+1, right)

            return self.mergeTWoLists(l1, l2)

        return dfs(0, n-1)
    
    def mergeTWoLists(self, l1: List[Optional[ListNode]], l2: List[Optional[ListNode]]) -> List[Optional[ListNode]]:
        
        dummy = ListNode(-1)
        curr = dummy

        while l1 and l2:
            if l1.val <= l2.val:
                curr.next = l1
                curr = l1
                l1 = l1.next
            else:
                curr.next = l2
                curr = l2
                l2 = l2.next

        if l1 == None:
            curr.next = l2
        elif l2 == None:
            curr.next = l1

        return dummy.next

        
        
        