class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        paths = []

        for _ in range(m):
            path = [0] * n
            paths.append(path)

        paths[0][0] = 1

        for row in range(m):
            for col in range(n):
                if row > 0:
                    paths[row][col] += paths[row - 1][col]

                if col > 0:
                    paths[row][col] += paths[row][col - 1]

        return paths[m - 1][n - 1]
