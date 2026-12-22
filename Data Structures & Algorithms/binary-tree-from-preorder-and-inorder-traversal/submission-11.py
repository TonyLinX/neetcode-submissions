# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        n = len(preorder)

        inorder_index = {}
        for i in range(n):
            inorder_index[inorder[i]] = i

        def dfs(pre_left: int, pre_right: int, in_left: int , in_right: int) -> Optional[TreeNode]:
            if pre_left > pre_right:
                return None
            
            root = TreeNode(preorder[pre_left])
            mid = inorder_index[root.val]

            left_size = (mid-1) - in_left + 1

            root.left = dfs(pre_left+1, pre_left+1+left_size-1, in_left, mid-1)
            root.right = dfs(pre_left+left_size+1, pre_right, mid+1, in_right)


            return root


        return dfs(0, n-1, 0, n-1)