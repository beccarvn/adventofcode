from adventofcode.model.base_solution import BaseSolution


class Solution(BaseSolution):
    def part1(self, input: str) -> int:
        waypoints = "roygbv"
        count = 0
        current = waypoints.find("r") # start on red

        for step in input.strip():
            next = waypoints.find(step)
            distance = 0
            if next > current:
                distance = next - current
            else:
                distance= (len(waypoints) - current) + next
            count += distance
            # print(f"{current} -> {next} = {distance}... total={count}")
            current = next
        return count


    def part2(self, input: str) -> int:
        input = input.strip()
        distance = 0
        instructions_used = 0
        # given that we start on a "r", "rvbgyo" is the order that will give the longest distance
        for letter in "rvbgyo":
            # a full loop to get back to this same letter is 6 units
            count = input.count(letter)
            distance += count * 6
            # if we still have instructions left to use, the jump to the next waypoint is going to be 5 units,
            # not 6. Preemptively subtract one now rather than trying to take care of it in the next loop.
            # Note: if there are unused letters, the next jump could actually be less than 5 units, but in that
            # case we will loop through here multiple times and subtract the difference one unit per loop.
            instructions_used += count
            if instructions_used < len(input):
                distance -= 1
        return distance
