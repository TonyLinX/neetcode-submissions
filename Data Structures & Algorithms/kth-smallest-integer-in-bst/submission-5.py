# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        """
        """
        count = 1
        res = float("INF")
        def dfs(root: Optional[TreeNode]) -> None:
            nonlocal count, res

            if root == None:
                return
            if res != float("INF"):
                return
                
            dfs(root.left)

            if count == k:
                res = root.val
            
            count += 1

            dfs(root.right)


        dfs(root)

        return res