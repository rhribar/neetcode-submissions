class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        rows = len(board)
        cols = len(board[0])

        directions = [[1, 0], [-1, 0], [0, 1], [0, -1]]

        visited = []

        for _ in range(rows):
            visited.append([False] * cols)

        def dfs(r, c, index):
            if index == len(word):
                return True

            if r < 0 or c < 0 or r >= rows or c >= cols or word[index] != board[r][c] or visited[r][c]:
                return False

            # We successfully matched the final character.
            if index == len(word) - 1:
                return True

            visited[r][c] = True

            for dr, dc in directions:
                if dfs(r + dr, c + dc, index + 1):
                    visited[r][c] = False
                    return True

            # Make this cell available to other paths.
            visited[r][c] = False
            return False

        for r in range(rows):
            for c in range(cols):
                if dfs(r, c, 0):
                    return True

        return False