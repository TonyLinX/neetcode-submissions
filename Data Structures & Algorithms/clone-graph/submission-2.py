"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if node == None:
            return None

        oldTonew = {}

        def dfs(old_node: Optional['Node']) -> Optional['Node']:
            if old_node in oldTonew:
                return oldTonew[old_node]

            new_node = Node(old_node.val)
            oldTonew[old_node] = new_node
            
            for old_neighbor in old_node.neighbors:
                new_neighbor = dfs(old_neighbor)
                new_node.neighbors.append(new_neighbor)

            return new_node

        dfs(node)

        return oldTonew[node]