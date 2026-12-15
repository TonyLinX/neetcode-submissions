"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        
        oldToNew = {}
        
        def dfs(old: Optional['Node']) -> Optional['Node']:
            if old == None:
                return None
                
            if old in oldToNew:
                return oldToNew[old]
            new_node = Node(old.val)
            oldToNew[old] = new_node

            for old_neighbor in old.neighbors:
                new_neighbor = dfs(old_neighbor)
                new_node.neighbors.append(new_neighbor)

            return new_node

        return dfs(node)