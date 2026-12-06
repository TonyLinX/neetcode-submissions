# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        """
        * 題目: 給你一棵二元樹，以及 p 與 q 的節點。找到最低的共同祖先。
        * 想法: 題目是一棵二元數，且沒有任何重複的節點，根據 二元樹的性質，我們可以找到一個唯一的一條路徑。共同的祖先代表的意思就是要有這兩個子節點，
        並且把牠們分開來，只要 p and q 都小於目前的 curr，代表還沒有分開，且都在左子樹，所以 curr 要往左子樹走，反之往右子樹走，直到curr 就是
        p or q 或者分開他們了，救回傳 curr。 T:O(H), S:O(1) 
        """


        curr = root

        while curr:
            if q.val < curr.val and p.val < curr.val:
                curr = curr.left
            elif q.val > curr.val and p.val > curr.val:
                curr = curr.right
            elif curr.val == q.val or curr.val == p.val:
                return curr
            else:
                return curr
        
        return None

        
