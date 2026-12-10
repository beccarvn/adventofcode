from collections import namedtuple

from adventofcode.model.base_solution import BaseSolution
from adventofcode.util.data_util import to_lines

Point = namedtuple('Point', ['x', 'y'])

class Solution(BaseSolution):

    def part1(self, input: str) -> int:
        points = self.parse_input(input)
        max_area = 0
        for a in range(len(points)-1):
            for b in range(a+1, len(points)):
                this_area = self.area(points[a], points[b])
                max_area = max(max_area, this_area)
        return max_area


    def part2(self, input: str) -> int:
        return 0


    def parse_input(self, input: str) -> list[Point]:
        points = []
        for line in to_lines(input):
            points.append(Point(*map(int, line.split(','))))
        return sorted(points)


    def area(self, a: Point, b: Point) -> int:
        x = max(a.x, b.x) - min(a.x, b.x) + 1
        y = max(a.y, b.y) - min(a.y, b.y) + 1
        return x * y
