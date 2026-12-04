# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        """
        * 題目: 給你一棵樹，把所有左子樹與右子樹對調。
        # * 想法: 每一個node都會是子樹，所以每一個 node 都要遍歷做一次對調，對調方式就 temp 暫存左子樹，然後
        root.left = root.right, roor.right = temp。為了遍歷樹上每一個 node可以使用 dfs先便利左子樹在遍歷
        右子樹，對調方式就 temp 暫存左子樹，然後 root.left = root.right, roor.right = temp。 T:O(N), S:O(1)。最後回傳 root
        """
        def dfs(root: Optional[TreeNode]) -> None:
            if root == None:
                return
            temp = root.left
            root.left = root.right
            root.right = temp
            
            dfs(root.left)
            dfs(root.right)

        dfs(root)

        return root