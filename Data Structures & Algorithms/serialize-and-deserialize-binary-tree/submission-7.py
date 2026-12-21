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
        if root == None:
            return ""
        q.append(root)

        while q:
            l = len(q)
            for i in range(l):
                top = q.popleft()
                if top != None:
                    res.append(str(top.val))
                    if top.left:
                        q.append(top.left)
                    else:
                        q.append(None)
                    if top.right:
                        q.append(top.right)
                    else:
                        q.append(None)
                else:
                    res.append("N")

        return ",".join(res)
        
    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:
        if data == "":
            return None
        nodes = data.split(",")
        
        root = TreeNode(int(nodes[0]))
        q = deque()
        q.append(root)
        i = 1
        while q:
            l = len(q)
            for j in range(l):
                top = q.popleft()
                left = nodes[i]
                right = nodes[i+1]
                i += 2
                if left != "N":
                    left_node = TreeNode(int(left))
                    top.left = left_node
                    q.append(left_node)
                if right != "N":
                    right_node = TreeNode(int(right))
                    top.right = right_node
                    q.append(right_node)
            
        return root
        
        



