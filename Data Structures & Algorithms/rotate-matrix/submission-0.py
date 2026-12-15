class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        
        n = len(matrix)

        # Transpose: swap across the main diagonal.
        for row in range(n):
            for column in range(row + 1, n):
                matrix[row][column], matrix[column][row] = matrix[column][row], matrix[row][column]
        # Reverse each row for a 90-degree clockwise rotation.
        for row in matrix:
            row.reverse() 

        
        ''' n = len(matrix)

        for row in range(n):
            for col in range(row + 1, n):
                matrix[row][col], matrix[col][row] = matrix[col][row], matrix[row][col]

            for row in matrix:
                row.reverse() '''