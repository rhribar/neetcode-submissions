class Solution:
    def islandPerimeter(self, grid: List[List[int]]) -> int:
        count_walls = 0
        
        for row in range(len(grid)):
            for column in range(len(grid[0])):
                if grid[row][column] == 0:
                    continue

                count_walls += 4

                # check above
                if row > 0 and grid[row - 1][column] == 1:
                    count_walls -= 2

                if column > 0 and grid[row][column - 1] == 1:
                    count_walls -= 2
                

        return count_walls

                # check left