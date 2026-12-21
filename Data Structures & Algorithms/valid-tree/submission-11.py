class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        seen = set()
        graph = defaultdict(list)

        for edge in edges:
            graph[edge[0]].append(edge[1])
            graph[edge[1]].append(edge[0])

        def dfs(node: int, parent: int) -> bool:
            if node in seen:
                return False
            seen.add(node)
            for neighbor in graph[node]:
                if neighbor != parent:
                    if not dfs(neighbor, node):
                        return False
            return True

        return dfs(0, -1) and len(seen) == n