class Solution:
    def minPathSum(self, grid: List[List[int]]) -> int:
        paths_cost = []

        rows = len(grid)
        cols = len(grid[0])

        for _ in range(rows):
            path = [float('inf')] * cols
            paths_cost.append(path)

        paths_cost[0][0] = grid[0][0]

        for row in range(rows):
            for col in range(cols):
                current_cell_cost = grid[row][col]

                if row > 0:
                    prev_cost = paths_cost[row - 1][col]
                    best_cost_so_far = paths_cost[row][col]
                    current_cell_cost = grid[row][col]

                    candidate_cost = prev_cost + current_cell_cost

                    paths_cost[row][col] = min(
                        best_cost_so_far,
                        candidate_cost,
                    )

                if col > 0:
                    prev_cost = paths_cost[row][col - 1]
                    best_cost_so_far = paths_cost[row][col]
                    current_cell_cost = grid[row][col]

                    candidate_cost = prev_cost + current_cell_cost

                    paths_cost[row][col] = min(
                        best_cost_so_far,
                        candidate_cost,
                    )

        return paths_cost[rows - 1][cols - 1]