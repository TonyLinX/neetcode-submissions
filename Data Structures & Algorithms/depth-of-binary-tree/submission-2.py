# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        """
        * 給你一棵樹，回傳最深的深度。
        * 每一個節點要回傳的是這個子節點是從 None 到他，最大已經有多少高度，可以用 dfs 遍歷所有點， 
        return max(dfs(root.left), dfs(root.right))
        """
        def dfs(root: Optional[TreeNode]) -> int:
            if root == None:
                return 0
            return  max(dfs(root.left) + 1, dfs(root.right)+1)

        return dfs(root)


        