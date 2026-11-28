class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        # Check every row.
        for row in board:
            count_dict = {}

            for element in row:
                if element == ".":
                    continue

                count_dict[element] = count_dict.get(element, 0) + 1

                if count_dict[element] > 1:
                    return False

        # Check every column.
        for column in range(9):
            count_dict = {}

            for row in range(9):
                element = board[row][column]

                if element == ".":
                    continue

                count_dict[element] = count_dict.get(element, 0) + 1

                if count_dict[element] > 1:
                    return False

        # Check every 3×3 box.
        for box_row in range(0, 9, 3):
            for box_column in range(0, 9, 3):
                count_dict = {}

                for row in range(box_row, box_row + 3):
                    for column in range(box_column, box_column + 3):
                        element = board[row][column]

                        if element == ".":
                            continue

                        count_dict[element] = count_dict.get(element, 0) + 1

                        if count_dict[element] > 1:
                            return False

        return True