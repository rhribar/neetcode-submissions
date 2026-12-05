class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        rows, cols = len(grid), len(grid[0])
        visited = set()
        max_area = 0

        def traverse(r, c):
            if min(r,c) < 0 or r == rows or c == cols or (r,c) in visited or grid[r][c] == 0:
                return 0

            area = 1
            visited.add((r,c))

            area += traverse(r+1,c)
            area += traverse(r-1,c)
            area += traverse(r,c+1)
            area += traverse(r,c-1)
            return area

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1 and (r,c) not in visited:
                    island_area = traverse(r,c)
                    max_area = max(max_area, island_area)
        return max_area