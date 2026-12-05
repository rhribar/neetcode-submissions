class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        """Build an undirected adjacency list.
            Keep a global visited set.
            Loop through every vertex 0 ... n-1.
            If a vertex is unvisited, start DFS and increment components.
            DFS marks its entire component visited."""

        
        graph = defaultdict(list)

        for a, b in edges:
            graph[a].append(b)
            graph[b].append(a)

        visited = set()

        components = 0

        def dfs(node):
            visited.add(node)

            for neighbor in graph[node]:
                if neighbor not in visited:
                    dfs(neighbor)

        for vertex in range(n):
            if vertex not in visited:
                dfs(vertex)
                components += 1

        return components


        ''' graph = [[] for _ in range(n)]

        for a, b in edges:
            graph[a].append(b)
            graph[b].append(a)

        visited = set()

        def dfs(node):
            if node == destination:
                return True

            visited.add(node)

            for neighbor in graph[node]:
                if neighbor not in visited and dfs(neighbor):
                    return True

            return False

        return dfs(source) '''