# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        """
        * 題目: 給你一棵二元數，判斷他是否是 BST。這棵樹，一訂有一個節點，有正數與負數。
        * 想法: 
        """
        down, up = float("-INF"), float("INF")

        def dfs(root: Optional[TreeNode], up: int, down: int) -> bool:
            if root == None:
                return True
            if not (down < root.val < up):
                return False

            return dfs(root.left, root.val, down) and dfs(root.right, up, root.val)

        return dfs(root, up, down)

