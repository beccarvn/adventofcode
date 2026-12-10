from collections import deque, namedtuple
from math import floor

from adventofcode.model.base_solution import BaseSolution

Entry = namedtuple("Entry", ["display", "num_presses"])

class Solution(BaseSolution):

    def part1(self, input: str) -> int:
        reachable_nums = set()
        max_presses = 3

        # program the buttons from the input
        buttons = self.parse_input(input)
        # initialize the queue
        queue = deque()
        queue.append(Entry(0, 0))

        # try all the button combos up to max_presses
        while len(queue) > 0:
            entry = queue.popleft()
            num_presses = entry.num_presses + 1
            for button in buttons:
                new_display = button(entry.display)
                reachable_nums.add(new_display)
                if num_presses < max_presses:
                    queue.append(Entry(new_display, num_presses))            
        return sum(reachable_nums)


    def part2(self, input: str) -> int:
        reachable_nums = set()
        max_value = 9999

        # program the buttons from the input
        buttons = self.parse_input(input)
        # initialize the queue
        queue = deque()
        queue.append(0)

        # try the button combos
        while len(queue) > 0:
            display = queue.popleft()
            if display not in reachable_nums:
                reachable_nums.add(display)
                for button in buttons:
                    new_display = button(display)
                    if new_display <= max_value:
                        queue.append(new_display)
        return sum(reachable_nums)


    def parse_input(self, input: str):
        button_list = []
        commands = input.strip().split(" ")
        for command in commands:
            command = command[1:len(command)-1] # remove the brackets
            if len(command) == 1:
                digit = int(command)
                lam = lambda disp, val=digit: 10 * disp + val
            elif command == "oct":
                lam = lambda disp: int(oct(disp)[2:])
            elif command == "bksp":
                lam = lambda disp: disp // 10
            elif command[0] == "*":
                digit = int(command[1:])
                lam = lambda disp, val=digit: disp * val
            elif command[0] == "/":
                digit = int(command[1:])
                lam = lambda disp, val=digit: floor(disp/val)
            elif command.find("->") == 1:
                find = command[0]
                replace = command[3]
                lam = lambda disp, f=find, r=replace: int(str(disp).replace(f, r))
            else:
                raise ValueError(f"unrecognized command: {command}")
            button_list.append(lam)
        return button_list