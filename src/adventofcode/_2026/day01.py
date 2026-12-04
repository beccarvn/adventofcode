import math
from adventofcode.model.base_solution import BaseSolution
from adventofcode.util.data_util import to_lines

class Solution(BaseSolution):
    def part1(self, input: str) -> int:
        counts = self._process_input(input)
        return math.prod([int(entry[0]) for entry in counts[-3:]])


    def part2(self, input: str) -> int:
        counts = self._process_input(input)
        return math.prod([int(entry[0]) for entry in counts[:3]])


    def _process_input(self, input: str):
        data = to_lines(input)
        raw_counts = dict()
        for line in data:
            value = line.rstrip()
            raw_counts[value] = raw_counts.get(value, 0) + 1
        counts = list(sorted(raw_counts.items(), key=lambda item: item[1]))
        return counts
