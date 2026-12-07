import math
from adventofcode.model.base_solution import BaseSolution
from adventofcode.util.data_util import to_lines
from collections import namedtuple

class Solution(BaseSolution):

    Instruction = namedtuple('Instruction', ['dir', 'ticks'])

    def part1(self, input: str) -> int:
        count = 0 # counting the times the dial stops at 0
        dial = 50
        for line in to_lines(input):
            instruction = self.parse_line(line)
            # the % 100 is because full rotations are irrelevant to the end value
            dial = dial + (instruction.dir * (instruction.ticks % 100))
            if dial > 99:
                dial -= 100
            elif dial < 0:
                dial += 100
            if dial == 0:
                count += 1
        return count


    def part2(self, input: str) -> int:
        count = 0 # counting the times the dial touches 0, stopping or passing
        dial = 50
        for line in to_lines(input):
            instruction = self.parse_line(line)
            # full rotations touch 0 without changing the end value
            count += instruction.ticks // 100
            # handle the remaining ticks
            new_dial = dial + (instruction.dir * (instruction.ticks % 100))
            if new_dial == 0:
                count += 1
            elif new_dial > 99:
                new_dial -= 100
                count += 1
            elif new_dial < 0:
                if dial != 0:
                    # if the dial was previously at 0 and a partial rotation put it
                    # below 0, we just turned left, we didn't pass 0
                    count += 1
                new_dial += 100
            dial = new_dial
        return count


    def parse_line(self, line):
        dir = 1 if line[0] == "R" else -1 # right increases the number, left decreases
        ticks = int(line[1:])
        return self.Instruction(dir, ticks)