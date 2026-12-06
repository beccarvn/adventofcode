from adventofcode.model.base_solution import BaseSolution
from adventofcode.util.data_util import to_lines

class Solution(BaseSolution):
    def part1(self, input: str) -> int:
        houses = set()
        position = (0, 0)
        houses.add(position)
        for step in input.strip():
            position = self.move(position, step)
            houses.add(position)
        return len(houses)

    
    def part2(self, input: str) -> int:
        houses = set()
        santa = robosanta = (0, 0)
        houses.add(santa)
        for i, step in enumerate(input.strip()):
            if i % 2 == 0:
                santa = self.move(santa, step)
                houses.add(santa)
            else:
                robosanta = self.move(robosanta, step)
                houses.add(robosanta)
        return len(houses)


    def move(self, position, step):
        match step:
            case "^":
                return (position[0], position[1] + 1)
            case "v":
                return (position[0], position[1] - 1)
            case ">":
                return (position[0] + 1, position[1])
            case "<":
                return (position[0] - 1, position[1])
        raise ValueError(f"{step} is not a valid input")