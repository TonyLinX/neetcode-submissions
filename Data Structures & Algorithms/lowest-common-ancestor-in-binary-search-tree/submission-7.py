# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        """
        * 題目: 給以一個BST ，以及兩個 treenode，找到他們共同的最低祖先。
        * 想法: 用 dfs 遍歷每一個，只要某一個 node 的value 可以分開這兩個node，或者剛好其中一個點是 p or q，代表此node，就是
        他們的共同祖先，這裡的 p and q 沒有說明誰比較大或比較小。 T:O(N), S:O(H)
        """

        curr = root
        while curr:
            if p.val < curr.val and q.val < curr.val:
                curr = curr.left
            elif p.val > curr.val and q.val > curr.val:
                curr = curr.right
            elif curr.val == q.val or curr.val == p.val:
                return curr
            else:
                return curr

        return curr