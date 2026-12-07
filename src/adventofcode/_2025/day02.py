import textwrap
from adventofcode.model.base_solution import BaseSolution

class Solution(BaseSolution):

    def part1(self, input: str) -> int:
        sum = 0
        id_spans = input.strip().split(',')
        for id_span in id_spans:
            min, max = id_span.split('-')
            for idnum in range(int(min), int(max)+1):
                id = str(idnum)
                half = len(id) // 2
                if id[:half] == id[half:]:
                    sum += idnum
        return sum


    def part2(self, input: str) -> int:
        sum = 0
        id_spans = input.strip().split(',')
        for id_span in id_spans:
            min, max = id_span.split('-')
            for idnum in range(int(min), int(max)+1):
                id = str(idnum)
                half = len(id) // 2
                for chunksize in range(1, half+1):
                    if len(id) % chunksize == 0:
                        chunkset = set([id[i:i+chunksize] for i in range(0, len(id), chunksize)])
                        if len(chunkset) == 1:
                            sum += idnum
                            break # avoid double-counting numbers like 1111
        return sum