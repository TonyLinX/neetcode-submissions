# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        res = float("-INF")


        def dfs(root: Optional[TreeNode]) -> int:
            nonlocal res
            if root == None:
                return 0

            left_subtree = dfs(root.left)
            right_subtree = dfs(root.right)
            
            res = max(res, root.val, root.val + left_subtree, root.val + right_subtree, root.val + left_subtree + right_subtree)

            return max(root.val, root.val+ left_subtree, root.val + right_subtree)

        
        dfs(root)

        return res