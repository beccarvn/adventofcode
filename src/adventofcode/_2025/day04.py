from adventofcode.model.base_solution import BaseSolution
from adventofcode.util.data_util import to_grid, to_lines


class Solution(BaseSolution):

    def part1(self, input: str) -> int:
        grid = to_lines(input)
        accessible = 0
        for row in range(len(grid)):
            for col in range(len(grid[row])):
                if grid[row][col] == "@" and self.count_neighbors(grid, row, col) < 4:
                    accessible += 1
        return accessible


    def part2(self, input: str) -> int:
        grid = to_grid(input)
        total_removed = 0
        newly_removed = None
        while newly_removed != 0:
            newly_removed = 0
            for row in range(len(grid)):
                for col in range(len(grid[row])):
                    if grid[row][col] == "@" and self.count_neighbors(grid, row, col) < 4:
                        newly_removed += 1
                        grid[row][col] = "."
            total_removed += newly_removed    
        return total_removed


    def count_neighbors(self, grid: list, row: int, col: int) -> int:
        neighbors = 0
        for row_offset in [-1, 0, 1]:
            this_row = row + row_offset
            if 0 <= this_row < len(grid):
                for col_offset in [-1, 0, 1]:
                    this_col = col + col_offset
                    if 0 <= this_col < len(grid[this_row]) and grid[this_row][this_col] == "@":
                            neighbors += 1
        # the -1 is because the loop also checks the current square, which does not neighbor itself
        return neighbors - 1

