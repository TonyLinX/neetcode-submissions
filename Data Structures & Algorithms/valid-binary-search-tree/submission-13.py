# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        def dfs(curr: Optional[TreeNode], top: float, down: float) -> bool:
            if curr == None:
                return True
            if not (down < curr.val < top):
                return False
            
            return dfs(curr.left, curr.val, down) and dfs(curr.right, top, curr.val)
        
        return dfs(root, float("INF"), float("-INF"))