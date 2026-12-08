import codecs

from adventofcode.model.base_solution import BaseSolution
from adventofcode.util.data_util import to_lines


class Solution(BaseSolution):

    def part1(self, input: str) -> int:
        literal_chars = 0
        memory_chars = 0
        for line in to_lines(input):
            line = line.strip()
            literal_chars += len(line)
            memory_chars += len(codecs.decode(line[1:-1], "unicode_escape"))
        return literal_chars - memory_chars

    def part2(self, input: str) -> int:
        literal_chars = 0
        encoded_chars = 0
        for line in to_lines(input):
            line = line.strip()
            literal_chars += len(line)
            # it doesn't ask us to actually encode the line, just to determine its length
            encoded_chars += len(line) + 2 + line.count("\"") + line.count("\\")
        return encoded_chars - literal_chars