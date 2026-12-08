import hashlib

from adventofcode.model.base_solution import BaseSolution


class Solution(BaseSolution):
    def part1(self, input: str) -> int:
        input = input.strip()
        return self.find_hash_with_prefix(input, "00000")

    
    def part2(self, input: str) -> int:
        input = input.strip()
        return self.find_hash_with_prefix(input, "000000")

    def find_hash_with_prefix(self, key, prefix):
        i = 1
        while True:
            value = key + str(i)
            hash = hashlib.md5(value.encode()).hexdigest()
            if hash.find(prefix) == 0:
                break
            i += 1
        return i
