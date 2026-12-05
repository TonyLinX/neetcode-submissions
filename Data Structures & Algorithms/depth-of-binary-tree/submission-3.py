# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        """
        * 題目: 給你一棵二元樹， 回傳樹的高度。
        * 想法: dfs遍歷每一棵二元樹，這個 dfs 回傳的是每一個 node 作為 root的
        最大高度是多少，計算方式就是 max(dfs(root.left), dfs(root.right)) + 1。
        這個
        dfs的base case 就是遇到 None 回傳 0，T:O(N),S:O(H)
        """
        def dfs(root: Optional[TreeNode]) ->int:
            if root == None:
                return 0

            return max(dfs(root.left), dfs(root.right)) + 1

        return dfs(root)