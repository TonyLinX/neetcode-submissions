
class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:

        graph = defaultdict(list)
        
        for edge in edges:
            graph[edge[0]]
            graph[edge[1]]
        
        for edge in edges:
            graph[edge[0]].append(edge[1])
            graph[edge[1]].append(edge[0])

        seen = set()
        count = 0
        def dfs(node: int, parent: float) -> bool:
            nonlocal count
            if node in seen:
                return False
            count += 1
            seen.add(node)

            for neighbor in graph[node]:
                if neighbor != parent:
                    if not dfs(neighbor, node):
                        return False

            return True

        temp1 = dfs(0, float("INF"))

        print(count, temp1)
        return count == n and temp1
            
    