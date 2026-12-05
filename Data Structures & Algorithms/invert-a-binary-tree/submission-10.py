# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        """
        * 題目: 給你一棵二元樹，swap所有左子樹與右子樹
        * 想法: 用 dfs 遍歷每一個點，每一個點要去做swap，swap完，就遍歷到左子樹
        與右子樹去做swap，dfs結束條件是當遇到None就回傳none。 T:O(N), S:O(H)。
        """
        def dfs(root: Optional[TreeNode])->None:
            if root == None:
                return
            temp = root.left
            root.left = root.right
            root.right = temp

            dfs(root.left)
            dfs(root.right)
            
        dfs(root)
        return root