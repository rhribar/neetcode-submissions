from collections import defaultdict
from typing import List


class Solution:
    def calcEquation(
        self,
        equations: List[List[str]],
        values: List[float],
        queries: List[List[str]],
    ) -> List[float]:
        graph = defaultdict(list)

        for (numerator, denominator), value in zip(equations, values):
            graph[numerator].append((denominator, value))
            graph[denominator].append((numerator, 1 / value))

        def dfs(current, target, product, visited):
            if current == target:
                return product

            visited.add(current)

            for neighbor, weight in graph[current]:
                if neighbor not in visited:
                    result = dfs(
                        neighbor,
                        target,
                        product * weight,
                        visited,
                    )

                    if result != -1.0:
                        return result

            return -1.0

        results = []

        for numerator, denominator in queries:
            if numerator not in graph or denominator not in graph:
                results.append(-1.0)
                continue

            result = dfs(
                numerator,
                denominator,
                1.0,
                set(),
            )
            results.append(result)

        return results