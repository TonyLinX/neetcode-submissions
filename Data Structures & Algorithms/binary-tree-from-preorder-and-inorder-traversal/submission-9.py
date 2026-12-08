# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        """
        * 題目: 透過 preorder and inorder 組成一棵二元樹。
        * 想法: preorder 有一個性質，第一個元素就是根結點。 透過這個根節點去  inorder 找 index， index 前面
        就是左子樹， index 後面就是右子樹。 那在 inorder 裡面區分左子樹與右子樹之後，他們的長度，就可以讓你去找
        preorder 哪些是左子樹，哪些是右子樹。建立方向是由上至下(我不知道為甚麼)，使用 dfs 去建立整棵樹，每一個
        節點回傳的東西是代表以這個節點為 root，下面的子節點以按照順序建立成一棵樹。
        """
        
        # inorder_index = {}
        # for i in range(0, len(inorder)):
        #     inorder_index[inorder[i]] = i
        
        # n = len(preorder)

        # def dfs(pre_left:int, pre_right:int, in_left:int, in_right:int):
        #     # base case 代表沒有node可以繼續建樹， 用preleft 還是 inleft 都可以，因為兩個都會是一樣的
        #     if pre_left > pre_right:
        #         return None

        #     # 建立根結點， preorder 的第一個元素都是某棵樹的 root
        #     root_val = preorder[pre_left]
        #     root = TreeNode(root_val)

        #     # 找到 root 在 inorder 的 index，分出左子樹與右子樹
        #     mid = inorder_index[preorder[pre_left]]

        #     # 計算左子樹的長度
        #     left_size = (mid - 1) - in_left + 1

        #     # 遞迴
        #     root.left = dfs(
        #         pre_left + 1,
        #         (pre_left + 1) + left_size - 1,
        #         in_left, 
        #         mid - 1
        #     )
        #     root.right = dfs(
        #         pre_left + left_size + 1, 
        #         pre_right, 
        #         mid + 1, 
        #         in_right
        #     )

        #     # 回傳的東西代表的是此root 以下都是建好的樹
        #     return root

        
        # return dfs(0, n-1, 0, n-1)

        """
        * 題目: 使用 preorder 與 inorder 來建成一棵樹
        * 想法: preorder 的特性，第一個節點是整棵樹的 root。 用這個 root.val  去找到 inorder 裡面的 index (mid)， mid 
        是左子樹，mid 右邊是右子樹。計算完長度，就可以回到 preorder 去找到 preorder 哪些是左子樹與右子樹。
        所以可以發現 root 左子樹與右子樹都區分好了，更新 preorder 與 inorder，就可以遞迴下去把左子樹與右子樹以下的樹建立好。
        dfs base case 就是當沒有任何節點要去建，就回傳None，其餘每一次 dfs 回傳的就是這個節點作為 root 以下樹都建立好了。
        T:O(N), S:O(H)
        """
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:

        n = len(inorder)
        inorder_index = {}

        for i in range(n):
            inorder_index[inorder[i]] = i

        
        def dfs(pre_left: int, pre_right: int, in_left:int , in_right:int) -> Optional[TreeNode]:
            if pre_left > pre_right:
                return None

            root = TreeNode(preorder[pre_left])
            mid = inorder_index[root.val]

            left_size = (mid-1) - in_left + 1
            
            # recursive
            root.left = dfs(pre_left + 1, pre_left + 1 + left_size - 1, in_left, mid-1)
            root.right = dfs(pre_left + left_size + 1, pre_right, mid+1, in_right)

            return root

        return dfs(0, n-1, 0, n-1)



        