# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Codec:
    
    # Encodes a tree to a single string.
    def serialize(self, root: Optional[TreeNode]) -> str:
        res = []
        q = deque()
        q.append(root)
        while q:
            n = len(q)
            for i in range(n):
                top = q.popleft()
                if top != None:
                    if top.left != None:
                        q.append(top.left)
                    else:
                        q.append(None)
                    if top.right:
                        q.append(top.right)
                    else:
                        q.append(None)
                    res.append(str(top.val))
                else:
                    res.append("N")
        print(res)
        return ",".join(res)
    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:
        nodes = data.split(",")
        l = len(nodes)
        q = deque()
        root = TreeNode(int(nodes[0])) if nodes[0] != "N" else None
        if root == None:
            return None
        q.append(root)

        i = 1
        while q:
            n = len(q)

            for k in range(n):
                top = q.popleft()
                left = TreeNode(int(nodes[i])) if i < l and nodes[i] != "N" else None
                right = TreeNode(int(nodes[i+1])) if i < l and nodes[i+1] != "N" else None
                i += 2
                top.left = left
                top.right = right
                if left:
                    q.append(left)
                if right:
                    q.append(right)
            
        
        return root


            
