# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        """
        * 題目: 給你一棵二元樹， 把這個二元樹同一個depth 放在同一個 list，然後按照樹的最頂層，一路將相同層的 list放到答案中。
        * 想法: 可以用queue，先把root，放到 queue， pop出來的時候把 該 node的值，放到一個 list，丟入答案中，接下來也把該 node 的left與right放到
        queue裡面。
        """


        q = deque()
        if root:
            q.append(root)
        res = []

        while q:
            length = len(q)
            temp = []
            for i in range(length):
                top = q.popleft()
                temp.append(top.val)
                if top.left:
                    q.append(top.left)
                if top.right:
                    q.append(top.right)
            
            res.append(temp)
        
        return res