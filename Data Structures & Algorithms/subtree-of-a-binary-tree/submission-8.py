# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        """
        * 題目: 判斷，subroot，是不是root的子樹。
        * 想法: 用 dfs 先找到跟 subroot root一樣val的node，找到之後，就開始比對，如果是
        same tree，就不用找，直接回傳  true，如果不是就繼續找直到所有點都便利，T:O(N+M)
        :S(H1+H2)
        """
        
        def dfs(root: Optional[TreeNode]) -> bool:
            if root is None:
                return False

            def sametree(root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
                if root is None and subRoot is not None or root is not None and subRoot is None:
                    return False
                elif root is None and subRoot is None:
                    return True
                elif root.val != subRoot.val:
                    return False
                    
                return sametree(root.left, subRoot.left) and sametree(root.right, subRoot.right)
                
            if root.val == subRoot.val:
                if sametree(root,subRoot):
                    return True


            return  dfs(root.left) or dfs(root.right)
        
        return dfs(root)

        