from adventofcode.model.base_solution import BaseSolution
from adventofcode.util.data_util import to_lines
    

class Solution(BaseSolution):

    def part1(self, input: str) -> int:
        lines = to_lines(input)
        beams, splitters = self.parse_part_one_input(lines)
        activated_splitters = 0
        for row in range(1, len(lines)):
            new_beams = set()
            for beam in beams:
                if(beam, row) in splitters:
                    activated_splitters += 1
                    new_beams.add(beam-1) # split left
                    new_beams.add(beam+1) # split right
                else:
                    new_beams.add(beam) # continue in a straight line
            beams = new_beams
        return activated_splitters
    

    def parse_part_one_input(self, lines):
        beams = set()
        splitters = []
        for y, line in enumerate(lines):
            for x, character in enumerate(line):
                if character == 'S':
                    beams.add(x)
                elif character == '^':
                    splitters.append((x, y))
        return beams, splitters


    def parse_part_two_input(self, input):
        lines = to_lines(input)
        grid = []
        for line in lines:
            row = list(line)
            for c in range(len(row)):
                if row[c] == '.':
                    row[c] = 0
            grid.append(row)
        return grid


    def part2(self, input: str) -> int:
        grid = self.parse_part_two_input(input)
        # handle the starter
        start_col = grid[0].index("S")
        grid[1][start_col] = 1
        # handle the rest of the tree
        for r in range(2, len(grid)):
            row = grid[r]
            prev_row = grid[r-1]
            for c in range(0, len(grid[r])):
                if row[c] == '^':
                    input = prev_row[c]
                    row[c-1] = input + row[c-1]
                    row[c+1] = input + row[c+1]
                elif str(prev_row[c]).isdigit() and prev_row[c] > 0:
                    row[c] += prev_row[c]
        return sum(grid[len(grid)-1])