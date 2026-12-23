class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        seen = set()

        adj_list = defaultdict(list)
        
        for i in range(n):
            adj_list[i]

        for edge in edges:
            adj_list[edge[0]].append(edge[1])
            adj_list[edge[1]].append(edge[0])


        def dfs(node: int):
            if node in seen:
                return
            seen.add(node)
            for neighbor in adj_list[node]:
                dfs(neighbor)

        res = 0
        for node in range(n):
            if node not in seen:
                dfs(node)
                res += 1


        return res