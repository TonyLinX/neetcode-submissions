# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        """
        * 題目: 給你一棵二元數，將整個二元素同層的node放到同一個 list，然後最後將所有的 list 由上層到下層的順序放入到另一個 list，回傳雙層list
        * 想法: 可以用queue， 先放入 root， 先計算這一層有多少個 node，知道要 popleft 幾次。每一次要做的事情就是 popleft， top node 的val放入
        # 到 res, 然後判別是否有左子樹或右子樹，加入queue裡面。 注意你的 root 可能為 None。T:O(N), S:O(W) 
        """
        if root == None:
            return []
        
        q = deque()
        q.append(root)
        res = []
        while q:
            w = len(q)
            temp = []
            for i in range(0, w):
                top = q.popleft()
                temp.append(top.val)
                if top.left:
                    q.append(top.left)
                if top.right:
                    q.append(top.right)

            res.append(temp)

        return res

