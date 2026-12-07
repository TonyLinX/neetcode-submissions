# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        
        nums = []

        def dfs(root: Optional[TreeNode])-> None:
            nonlocal nums
            if root == None:
                return 

            dfs(root.left)
            nums.append(root.val)
            dfs(root.right)


        dfs(root)

        return nums[k-1]



        