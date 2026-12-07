from adventofcode.model.base_solution import BaseSolution
from adventofcode.util.data_util import to_lines
from itertools import groupby

class Solution(BaseSolution):

    def part1(self, input: str) -> int:
        result = self.do_iterations(input.strip(), 40)
        return len(result)


    def part2(self, input: str) -> int:
        result = self.do_iterations(input.strip(), 50)
        return len(result)


    def do_iterations(self, string, rounds):
        round = 0
        while(round < rounds):
            newstring = ""
            for char, group in groupby(string):
                newstring += str(len(list(group))) + char
            string = newstring
            round += 1
        return string