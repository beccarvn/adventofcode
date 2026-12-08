import re

from adventofcode.model.base_solution import BaseSolution
from adventofcode.util.data_util import to_lines


class Solution(BaseSolution):
    def part1(self, input: str) -> int:
        count = 0
        for line in to_lines(input):
            no_forbidden = False if re.search('(ab|cd|pq|xy)', line) is not None else True
            three_vowels = True if re.search('(.*[aeiou].*){3,}', line) is not None else False
            has_duplicate = True if re.search(r"(.)\1", line) is not None else False
            if no_forbidden and three_vowels and has_duplicate:
                count += 1
        return count
    
    
    def part2(self, input: str) -> int:
        count = 0
        dupe = re.compile(r"(..).*\1")
        aba = re.compile(r"(.).\1")
        for line in to_lines(input):
            has_dupe = True if dupe.search(line) is not None else False
            has_aba = True if aba.search(line) is not None else False
            if has_aba and has_dupe:
                count += 1
        return count