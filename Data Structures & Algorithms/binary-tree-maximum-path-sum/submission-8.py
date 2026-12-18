# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        

        res = float("-INF")

        def dfs(root: Optional[TreeNode]) ->int:
            nonlocal res
            if root == None:
                return 0
            
            root_left = dfs(root.left)
            root_right = dfs(root.right)
            
            max_sum = max(root.val, root.val + root_left, root.val+ root_right)
            res = max(res, max_sum, root.val + root_left + root_right)

            return max_sum

        dfs(root)

        return res