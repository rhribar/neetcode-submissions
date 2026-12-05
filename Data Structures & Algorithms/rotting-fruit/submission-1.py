class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        rows, cols = len(grid), len(grid[0])
        queue = deque()
        fresh = 0

        for row in range(rows):
            for column in range(cols):
                if grid[row][column] == 2:
                    queue.append((row, column))
                elif grid[row][column] == 1:
                    fresh += 1

        dirs = [(1,0), (-1,0), (0,1), (0,-1)]
        time = 0

        while fresh > 0 and queue:
            length = len(queue)

            for i in range(length):
                r, c = queue.popleft()

                for dr, dc in dirs:
                    row, col = r + dr, c + dc

                    if row in range(rows) and col in range(cols) and grid[row][col] == 1:
                        grid[row][col] = 2
                        queue.append((row, col))
                        fresh -= 1
            time += 1

        return time if fresh == 0 else -1