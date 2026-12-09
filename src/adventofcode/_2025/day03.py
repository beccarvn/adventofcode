from adventofcode.model.base_solution import BaseSolution
from adventofcode.util.data_util import to_lines


class Solution(BaseSolution):

    def part1(self, input: str) -> int:
        joltage = 0
        for line in to_lines(input):
            tens_digit = self.find_max_digit(line, False)
            remaining_line = line[line.index(str(tens_digit))+1:]
            ones_digit = self.find_max_digit(remaining_line, True)
            joltage += (10 * tens_digit) + ones_digit
        return joltage

    """Finds and returns the largest digit in the string."""
    def find_max_digit(self, row: str, allow_last:bool):
        for i in range(9, 0, -1):
            position = row.find(str(i))
            if not allow_last and position == len(row) - 1:
                # if we're looking for something other than the ones digit, it can't
                # be the last character in the string even if that is the largest character
                continue
            elif -1 < position:
                return i


    def part2(self, input: str) -> int:
        return 0