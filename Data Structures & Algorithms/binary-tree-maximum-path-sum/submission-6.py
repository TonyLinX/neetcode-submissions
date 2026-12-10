# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        """
        * 題目: 給你一顆非None 的二元樹，回傳一條路徑的最大總和。
        * 想法: 因為要遍歷樹上的節點，可以用 dfs， base case 為 root == None 回傳0。
        回傳代表的意思是由這個節點作為起點他最大的路徑總和是多少，總共有三種選項，
        他自己，他自己加上左邊，他自己加上右邊。但這個不代表答案，因為dfs回傳是一定包含
        root，並且只由向下延伸，但題目並沒有這樣的規定，甚至可以由左子樹到右子樹這樣
        的路徑。所以需要一個額外的外部參數 res，去紀錄這些合法路徑的參數。那每一個節點
        會有四種合法路徑:
        1. 他自己
        2. 他自己加上佐子樹
        3. 他自己加上右子樹
        4. 他自己加上左子樹與右子樹
        跟原本最優的 res去做max。
        """
        res = float("-INF")
        def dfs(root: Optional[TreeNode]) -> int:
            nonlocal res

            if root == None:
                return 0
            
            # recursive
            left_sum = max(dfs(root.left), 0)
            right_sum = max(dfs(root.right), 0 )
            
            res = max(res, root.val, root.val + left_sum,
                      root.val + right_sum,
                      root.val + left_sum + right_sum)

            return root.val + max(left_sum, right_sum)

        dfs(root)
        return res
        
        