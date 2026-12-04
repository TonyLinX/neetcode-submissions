# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        """
        * 題目：刪除 Linked List 倒數第 n 個節點，回傳新的 head。
        * 想法： 為了找到從這面數是第幾個點，我們必須先找整個list的node數量(numbers)， 用 numbers - n 就會剛好是目標的節點(index)。
        建立 dummynode， preve代表目標 node 的前一個點，curr最終要代表目標節點，進行刪除。 prev = none, curr = head，只要做index次
        會使curr 剛好在目標 index 上。 T:O(N), S:O(1)
        """
        numbers = 0
        curr = head
        while curr:
            numbers += 1
            curr = curr.next
        index = numbers - n

        dummy = ListNode(-1)
        dummy.next = head

        prev = dummy
        curr = head
        for i in range(0, index):
            prev = curr
            curr = curr.next
        
        prev.next = curr.next
        curr.next = None

        return dummy.next
        
        

        