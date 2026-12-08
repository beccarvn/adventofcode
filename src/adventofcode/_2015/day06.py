from collections import namedtuple

from adventofcode.model.base_solution import BaseSolution
from adventofcode.util.data_util import to_lines

Point = namedtuple('Point', ['x', 'y'])

class Command:
    def __init__(self, line):
        parts = line.removeprefix("turn ").split(" ")
        self.cmd = parts[0]
        a = parts[1].split(',')
        b = parts[3].split(',')
        self.a = Point(int(a[0]), int(a[1]))
        self.b = Point(int(b[0]), int(b[1]))

    def __repr__(self):
        return f"command={self.cmd}, a={self.a}, b={self.b}"

    
class Solution(BaseSolution):
    def build_grid(self, value):
        grid = []
        for i in range(0,1000):
            grid.append([value]*1000)
        return grid


    def part1(self, input: str) -> int:
        grid = self.build_grid(False)
        # apply the commands to the grid
        for line in to_lines(input):
            cmd = Command(line)
            match(cmd.cmd):
                case "on":
                    for i in range(cmd.a.x, cmd.b.x + 1):
                        for j in range(cmd.a.y, cmd.b.y + 1):
                            grid[i][j] = True
                case "off":
                    for i in range(cmd.a.x, cmd.b.x + 1):
                        for j in range(cmd.a.y, cmd.b.y + 1):
                            grid[i][j] = False
                case "toggle":
                    for i in range(cmd.a.x, cmd.b.x + 1):
                        for j in range(cmd.a.y, cmd.b.y + 1):
                            grid[i][j] = not grid[i][j]
                case _:
                    raise ValueError(f"Unknown command {cmd.cmd}")
        # count the lights that are on
        count = 0
        for row in grid:
            for col in row:
                if col:
                    count += 1
        return count
    
    
    def part2(self, input: str) -> int:
        grid = self.build_grid(0)
        # apply the commands to the grid
        for line in to_lines(input):
            cmd = Command(line)
            match(cmd.cmd):
                case "on":
                    for i in range(cmd.a.x, cmd.b.x + 1):
                        for j in range(cmd.a.y, cmd.b.y + 1):
                            grid[i][j] += 1
                case "off":
                    for i in range(cmd.a.x, cmd.b.x + 1):
                        for j in range(cmd.a.y, cmd.b.y + 1):
                            grid[i][j] = max(grid[i][j] - 1, 0)
                case "toggle":
                    for i in range(cmd.a.x, cmd.b.x + 1):
                        for j in range(cmd.a.y, cmd.b.y + 1):
                            grid[i][j] += 2
                case _:
                    raise ValueError(f"Unknown command {cmd.cmd}")
        # sum the brightness of the lights
        count = 0
        for row in grid:
            for col in row:
                if col:
                    count += col
        return count