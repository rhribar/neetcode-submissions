class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        # paths[row][column] stores the number of different
        # ways to travel from the starting cell to this cell.
        paths = []

        for _ in range(m):
            path = [0] * n
            paths.append(path)

        # There is exactly one way to be at the starting cell:
        # begin there.
        paths[0][0] = 1

        for row in range(m):
            for column in range(n):
                # If there is a cell above, every path reaching
                # that cell can move down into the current cell.
                if row > 0:
                    paths[row][column] += paths[row - 1][column]

                # If there is a cell to the left, every path reaching
                # that cell can move right into the current cell.
                if column > 0:
                    paths[row][column] += paths[row][column - 1]

        # The bottom-right cell is the destination.
        return paths[m - 1][n - 1]