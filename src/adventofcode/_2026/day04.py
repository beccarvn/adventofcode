from itertools import batched

from adventofcode.model.base_solution import BaseSolution
from adventofcode.util.data_util import to_lines


class Solution(BaseSolution):
    def part1(self, input: str) -> int:
        instructions_used = 0
        for line in to_lines(input.strip()):
            line = line.strip()
            if line.count("?") >= len(line) - 1:
                # a barcode with at most 1 real character
                # can always be recreated with 1 instruction
                instructions_used += 1
            else:
                for i in range(1, len(line)+1):
                    if i == len(line) or self.test_instruction_count(line, i) == True:
                        instructions_used += i
                        break
        return instructions_used


    def part2(self, input: str) -> int:
        input = "".join(input.split())
        for i in range(1, len(input)+1):
             if i == len(input) or self.test_instruction_count(input, i) == True:
                return i


    def test_instruction_count(self, line, instruction_count):
        # divide the line into chunks of instruction_count length
        segments = list(batched(line, instruction_count))
        # and check to see if the nth characters in each chunk are the same
        for i in range(instruction_count):
            letters = set()
            for segment in segments:
                if i < len(segment) and segment[i] != "?":
                    letters.add(segment[i])
            if len(letters) > 1:
                return False
        return True