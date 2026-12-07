# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        """
        * 題目: 判斷兩棵樹是否是一樣的
        * 想法: 用Dfs便利兩顆的樹所有節點，每個節點要回傳的是以這個節點為root，他是否是一樣
        的。base case root ==none 回傳true。 T:O(N+M) S:O(H)
        """

        def dfs(p: Optional[TreeNode], q: Optional[TreeNode])-> bool:
            if p == None and q!= None or p != None and q== None:
                return False
            elif p == None and q == None:
                return True
            elif p.val != q.val:
                return False

            return dfs(p.left, q.left) and dfs(p.right, q.right)
            
        return dfs(p, q)