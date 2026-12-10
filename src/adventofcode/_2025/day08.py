from collections import namedtuple

from adventofcode.model.base_solution import BaseSolution
from adventofcode.util.data_util import to_lines

Point = namedtuple('Point', ['x', 'y', 'z'])
Line = namedtuple('Line', ['distance', 'pointA', 'pointB'])


class Solution(BaseSolution):

    def part1(self, input: str) -> int:
        points = self.parse_input(input)
        distances = self.calculate_distances(points)
        circuits = self.initialize_circuits(points)
        for i in range(1000):
            entry = distances[i]
            self.make_connection(entry.pointA, entry.pointB, circuits)
        circuits.sort(key=lambda x: len(x), reverse=True)
        answer = len(circuits[0] * len(circuits[1] * len(circuits[2])))
        return answer


    def part2(self, input: str) -> int:
        points = self.parse_input(input)
        distances = self.calculate_distances(points)
        circuits = self.initialize_circuits(points)
        i = 0
        while True:
            entry = distances[i]
            self.make_connection(entry.pointA, entry.pointB, circuits)
            if(len(circuits) == 1):
                break
            else:
                i += 1
        last_connection = distances[i]
        answer = last_connection.pointA.x * last_connection.pointB.x
        return answer


    def parse_input(self, input: str) -> list[Point]:
        points = []
        for line in to_lines(input):
            split = line.split(',')
            points.append(Point(int(split[0]), int(split[1]), int(split[2])))
        return points


    def get_distance(self, point_a: Point, point_b: Point):
        # we don't care what the distance *is*, just how it compares to other distances,
        # so we're not bothering to take the square root of the sum
        return pow(point_a.x - point_b.x, 2) + pow(point_a.y - point_b.y, 2) + pow(point_a.z - point_b.z, 2)


    def calculate_distances(self, points: list[Point]):
        distances = []
        for a in range(len(points)-1): # 0 to one before the end, since we won't have anything calculate for the last point
            for b in range(a+1, len(points)):
                distance = self.get_distance(points[a], points[b])
                distances.append(Line(distance, points[a], points[b]))
        distances.sort()
        return distances


    def initialize_circuits(self, points: list[Point]):
        circuits = []
        for point in points:
            circuits.append([point])
        return circuits


    def make_connection(self, pointA: Point, pointB: Point, circuits: list):
        a_index = None
        b_index = None
        # find the circuits that A and B belong to
        for i in range(len(circuits)):
            if pointA in circuits[i]:
                a_index = i
            if pointB in circuits[i]:
                b_index = i
            if a_index is not None and b_index is not None:
                break
        if a_index == b_index:
            pass # it's the same circuit, nothing to do here
        else:
            circuits[a_index].extend(circuits.pop(b_index))
