# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        
        def dfs(root: Optional[TreeNode], up: float, down: float)-> bool:
            if root == None:
                return True
            if not (down < root.val < up):
                return False
            
            return dfs(root.left, root.val, down) and dfs(root.right, up, root.val)

        return dfs(root, float("INF"), float("-INF"))