from adventofcode.model.base_solution import BaseSolution


class Solution(BaseSolution):

    def part1(self, input: str) -> int:
        # parse the input
        ranges = []
        ids = []
        parts = input.split('\n\n')
        for line in parts[0].splitlines():
            digits = line.split('-')
            ranges.append((int(digits[0]), int(digits[1])))
        for line in parts[1].splitlines():
            ids.append(int(line))
        ids.sort()
        ranges.sort()

        # process the input
        fresh_count = 0
        for id in ids:
            for entry in ranges:
                if entry[0] <= id <= entry[1]:
                    fresh_count += 1
                    break
        return fresh_count


    def part2(self, input: str) -> int:
        # parse the input
        ranges = []
        parts = input.split('\n\n')
        for line in parts[0].splitlines():
            digits = line.split('-')
            ranges.append((int(digits[0]), int(digits[1])))
        ranges.sort(reverse=True)

        # process the input
        safe_ranges = []
        safe_ids = 0
        while len(ranges) > 0: # loop until out of entries
            entry = ranges.pop()
            while len(ranges) > 0 and ranges[-1][0] <= entry[1]:
                entry = self.merge_ranges(entry, ranges.pop())
            safe_ranges.append(entry)
        # total up the number of safe ids
        for entry in safe_ranges:
            safe_ids += (entry[1] - entry[0]) + 1
        return safe_ids
    

    def merge_ranges(self, first: tuple, second: tuple):
        start = min(first[0], second[0])
        end = max(first[1], second[1])
        return (start, end)
