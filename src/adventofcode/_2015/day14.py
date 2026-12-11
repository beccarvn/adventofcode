from collections import namedtuple

from adventofcode.model.base_solution import BaseSolution
from adventofcode.util.data_util import to_lines

Deer = namedtuple("Deer", ["speed", "fly", "rest"])

class Solution(BaseSolution):

    def part1(self, input: str) -> int:
        reindeer = self.parse_input(input)
        results = []
        duration = 2503
        for deer in reindeer.values():
            distance = self.calc_distance(deer, duration)
            results.append(distance)
        return max(results)


    def part2(self, input: str) -> int:
        reindeer = self.parse_input(input)
        total_points = {}
        duration = 2503

        for name in reindeer:
            total_points[name] = 0

        for sec in range(1, duration + 1):
            winners = []
            winning_distance = 0
            for name, deer in reindeer.items():
                distance = self.calc_distance(deer, sec)
                if distance > winning_distance:
                    winning_distance = distance
                    winners = [name]
                elif distance == winning_distance:
                    winners.append(name)
            for winner in winners:
                total_points[winner] = total_points.get(winner) + 1

        return max(total_points.values())


    def calc_distance(self, deer: Deer, duration: int) -> int:
        cycle = deer.fly + deer.rest
        full_cycles = duration // cycle
        remaining_time = duration - (full_cycles * cycle)
        return (full_cycles * deer.speed * deer.fly) + (min(remaining_time, deer.fly) * deer.speed)

    
    def parse_input(self, input) -> dict:
        reindeer = {}
        lines = to_lines(input.strip())
        for line in lines:
            parts = line.split(" ")
            reindeer[parts[0]] = Deer(int(parts[3]), int(parts[6]), int(parts[13]))
        return reindeer