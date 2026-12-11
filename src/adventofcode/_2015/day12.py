import json
import re

from adventofcode.model.base_solution import BaseSolution


class Solution(BaseSolution):

    def part1(self, input: str) -> int:
        # undoubtably we're going to have to actually parse the
        # json in part 2, but this works just fine for part 1...
        sum = 0
        numbers = re.sub(r'[a-z\:\"\[\]\{\},]+', " ", input)
        for number in numbers.strip().split(" "):
            sum += int(number)
        return sum


    def part2(self, input: str) -> int:
        sum = 0
        data = json.loads(input)
        sum = self.process_list(data) # whee, recursion time
        return sum

    def process_list(self, data):
        sum = 0
        for entry in data:
            if isinstance(entry, int):
                sum += entry
            elif isinstance(entry, list):
                sum += self.process_list(entry)
            elif isinstance(entry, dict):
                sum += self.process_dict(entry)
            elif not isinstance(entry, str):
                # json.loads() converts ints so we can safely ignore all strings
                raise TypeError(f"no idea what to do with entry of type {type(entry)}")
        return sum


    def process_dict(self, data):
        sum = 0
        # first check for reds
        for value in data.values():
            if value == "red":
                return sum
        # if none found, process the dict
        for entry in data.values():
            if isinstance(entry, int):
                sum += entry
            elif isinstance(entry, list):
                sum += self.process_list(entry)
            elif isinstance(entry, dict):
                sum += self.process_dict(entry)
            elif not isinstance(entry, str):
                # json.loads() converts ints so we can safely ignore all strings
                raise TypeError(f"no idea what to do with entry of type {type(entry)}")
        return sum

