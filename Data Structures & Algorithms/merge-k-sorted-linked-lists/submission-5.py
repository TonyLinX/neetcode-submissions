# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        

        def dfs(left: int, right:int ) ->  Optional[ListNode]:
            if left > right:
                return None

            mid = (left + right) // 2

            if left == right:
                return lists[left]

            l1 = dfs(left, mid)
            l2 = dfs(mid+1, right)

            return self.merge(l1, l2)

        return dfs(0, len(lists)-1)

    def merge(self, l1: Optional[ListNode], l2:  Optional[ListNode]) -> Optional[ListNode]:
        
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

        if l1 is None:
            curr.next = l2
        else:
            curr.next = l1

        return dummy.next
        




            