# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        """
        # preorder的第一個元素代表誰是 root
        # inorder 在知道誰是 root 就可區分左子樹與右子樹
        # 可以發現第一次抓出了 root，還知道誰是左子樹與右子樹，同時還會知道左子樹的
        preorder 與 inorder 代表又可以用同樣的作法，只是preorder與 inorder 的
        範圍縮小了，這種就是divded and conquer 可以用遞回來解
        """
        # 遞迴的用意是要建立樹，由上到下不斷地找出 preorder 與 inorder 的區間
        #　然後建立一棵樹，回傳的內容就是以這個新建的node為 root 以下都建立成一棵樹了
        # base case 就是以下沒有其他節點需要建立救回傳None
        n = len(preorder)
        inorder_index = {}
        for i in range(n):
            inorder_index[inorder[i]] = i

        def dfs(pre_left, pre_right, in_left, in_right) -> Optional[TreeNode]:
            if pre_left > pre_right:
                return None
            root_val = preorder[pre_left]
            mid = inorder_index[root_val]
            root = TreeNode(root_val)
            left_size = (mid-1) - (in_left) + 1

            root.left = dfs(pre_left + 1, pre_left + 1 + left_size -1, in_left, mid-1)
            root.right = dfs(pre_left + 1 + left_size, pre_right, mid+1, in_right)

            return root
            
        return dfs(0, n-1, 0, n-1)
