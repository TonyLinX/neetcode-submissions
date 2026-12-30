# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        
        def isSameTree(root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
            if (root == None and subRoot != None or 
                root != None and subRoot == None):
                return False

            if root == None and subRoot == None:
                return True
            
            if root.val != subRoot.val:
                return False
                
            return isSameTree(root.left, subRoot.left) and isSameTree(root.right, subRoot.right) 

        def dfs(curr: Optional[TreeNode]) -> bool:
            if curr == None:
                return False

            if isSameTree(curr, subRoot):
                return True
            
            return dfs(curr.left) or dfs(curr.right)
        

        return dfs(root)