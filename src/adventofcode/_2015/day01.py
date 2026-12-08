from adventofcode.model.base_solution import BaseSolution


class Solution(BaseSolution):
    def part1(self, input: str) -> int:
        floor = 0
        return input.count("(") - input.count(")")

    def part2(self, input: str) -> int:
        floor = 0
        stepcount = 0
        for char in input:
            stepcount += 1
            if char == "(":
                floor += 1
            elif char == ")":
                floor -= 1
            if floor < 0:
                return stepcount
        return stepcount
