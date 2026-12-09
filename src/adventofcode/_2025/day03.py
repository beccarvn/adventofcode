from adventofcode.model.base_solution import BaseSolution
from adventofcode.util.data_util import to_lines


class Solution(BaseSolution):

    def part1(self, input: str) -> int:
        joltage = 0
        for line in to_lines(input):
            tens_digit = self.find_max_digit(line, 1)
            remaining_line = line[line.index(str(tens_digit))+1:]
            ones_digit = self.find_max_digit(remaining_line, 0)
            joltage += (10 * tens_digit) + ones_digit
        return joltage


    """Finds and returns the largest digit in the string."""
    def find_max_digit(self, row: str, remaining_places: int):
        for i in range(9, 0, -1):
            position = row.find(str(i))
            if position >= len(row) - remaining_places:
                # if we will be looking for additional digits, this one can't be too far to the right
                continue
            elif -1 < position:
                return i


    def part2(self, input: str) -> int:
        return 0