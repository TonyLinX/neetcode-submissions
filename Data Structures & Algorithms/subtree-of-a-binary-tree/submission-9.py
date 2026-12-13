# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        
        def isSameTree(root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
            if root == None and subRoot != None:
                return False
            elif root != None and subRoot == None:
                return False
            elif root == None and subRoot == None:
                return True
            elif root.val != subRoot.val:
                return False
            
            return isSameTree(root.left, subRoot.left) and isSameTree(root.right, subRoot.right)


        
        def dfs(root: Optional[TreeNode]) -> bool:
            if root == None:
                return False
            
            if root.val == subRoot.val:
                if isSameTree(root, subRoot):
                    return True
                
            return dfs(root.left) or dfs(root.right)


        return dfs(root)



    