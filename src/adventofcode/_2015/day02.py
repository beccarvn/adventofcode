from adventofcode.model.base_solution import BaseSolution
from adventofcode.util.data_util import to_lines


class Solution(BaseSolution):
    def part1(self, input: str) -> int:
        total = 0
        for line in to_lines(input):
            dims = list(map(int, line.strip().split("x")))
            dims.sort()
            total += (3 * dims[0] * dims[1]) + (2 * dims[0] * dims[2]) + (2 * dims[1] * dims[2])
        return total

    
    def part2(self, input: str) -> int:
        total = 0
        for line in to_lines(input):
            dims = list(map(int, line.strip().split("x")))
            dims.sort()
            total += (2 * dims[0]) + (2 * dims[1]) + (dims[0] * dims[1] * dims[2])
        return total
