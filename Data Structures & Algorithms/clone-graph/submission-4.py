"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        oldTonew = {}

        def dfs(node: Optional['Node']) -> Optional['Node']:
            if node == None:
                return None

            if node in oldTonew:
                return oldTonew[node]

            new_node = Node(node.val)
            oldTonew[node] = new_node

            for old_neighbor in node.neighbors:
                new_neighbor = dfs(old_neighbor)
                new_node.neighbors.append(new_neighbor)    

            return new_node 
        
        return dfs(node)