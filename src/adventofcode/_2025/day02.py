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
                    if len(id) % chunksize != 0:
                        # can't form equal chunks of this size
                        continue
                    chunks = textwrap.wrap(id, chunksize)
                    is_invalid_id = True
                    for i in range(1, len(chunks)):
                        if chunks[0] != chunks[i]:
                            # not a repeating pattern
                            is_invalid_id = False
                            continue
                    if is_invalid_id:
                        sum += idnum
                        break # prevent double-counting with a number like 1111
        return sum