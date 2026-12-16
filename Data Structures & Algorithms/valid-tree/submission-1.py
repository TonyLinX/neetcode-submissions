class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:

        adj_list = defaultdict(list)

        for edge in edges:
            adj_list[edge[0]].append(edge[1])
            adj_list[edge[1]].append(edge[0])
        
        seen = set()
        def dfs(node: int, parent: int) -> bool:
            if node in seen:
                return False

            seen.add(node)
            for adj in adj_list[node]:
                if adj == parent:
                    continue
                if not dfs(adj, node):
                    return False

            return True

        if not dfs(0, -1) or len(seen) != n:
            return False
            
        return True 