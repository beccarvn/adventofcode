import math
import re

from adventofcode.model.base_solution import BaseSolution
from adventofcode.util.data_util import to_lines


class Solution(BaseSolution):

    def part1(self, input: str) -> int:
        lines = to_lines(input)
        problems, operators = self.assemble_problems(lines)
        total = 0
        for i, problem in enumerate(problems):
            operator = operators[i]
            if operator == '*':
                total += math.prod(problem)
            elif operator == '+':
                total += sum(problem)
            else:
                raise ValueError(f"unrecognized operator: {operator}")
        return total


    def assemble_problems(self, lines):
        problems = []
        operators = []
        for i in range(0, len(self.get_tokens(lines[0]))):
            problems.append([])
        for line in lines[0:len(lines)-1]:
            for i, digit in enumerate(self.get_tokens(line)):
                problems[i].append(int(digit))
        for i, operator in enumerate(self.get_tokens(lines[len(lines)-1])):
            operators.append(operator)
        print(problems)
        print(operators)
        return problems, operators


    def get_tokens(self, line):
        return re.split("\\s+", line.strip())


    def part2(self, input: str) -> int:
        raw_lines = to_lines(input)
        ops = re.split("\\s+", raw_lines.pop().strip())
        lines = [list(line) for line in raw_lines]

        total = 0
        while len(ops) > 0:
            op = ops.pop()
            nums = []
            num = self.next_num(lines)
            while(num is not None):
                nums.append(num)
                num = self.next_num(lines)
            if op == '+':
                print(f"{nums} added is {sum(nums)}")
                total += sum(nums)
            else:
                print(f"{nums} multiplied is {math.prod(nums)}")
                total += math.prod(nums)
        return total


    def next_num(self, lines):
        string = ''
        if(len(lines[0])) > 0:
            for line in lines:
                string += line.pop()
        return None if string.strip() == '' else int(string)
