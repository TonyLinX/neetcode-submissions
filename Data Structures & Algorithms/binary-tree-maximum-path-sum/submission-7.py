# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        
        """
        
        """

        res = float("-INF")

        def dfs(root: Optional[TreeNode]) -> int:
            nonlocal res
            if root == None:
                return 0

            left_sum = dfs(root.left)
            right_sum = dfs(root.right)
            
            res = max(res, root.val, root.val + left_sum, root.val + right_sum, root.val + left_sum + right_sum)

            return max(root.val, root.val + left_sum, root.val+right_sum)

        dfs(root)


        return res
            
    
        