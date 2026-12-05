class Solution:
    def findRedundantConnection(self, edges: list[list[int]]) -> list[int]:
        parent = list(range(len(edges) + 1))
        rank = [1] * (len(edges) + 1)

        def find(node):
            while node != parent[node]:
                # Path compression: point toward the grandparent.
                parent[node] = parent[parent[node]]
                node = parent[node]

            return node

        def union(node_a, node_b):
            root_a = find(node_a)
            root_b = find(node_b)

            # They were already connected.
            if root_a == root_b:
                return False

            # Attach the smaller tree beneath the larger tree.
            if rank[root_a] < rank[root_b]:
                parent[root_a] = root_b
                rank[root_b] += rank[root_a]
            else:
                parent[root_b] = root_a
                rank[root_a] += rank[root_b]

            return True

        for node_a, node_b in edges:
            if not union(node_a, node_b):
                return [node_a, node_b]

        return []