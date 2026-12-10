from itertools import combinations

from adventofcode.model.base_solution import BaseSolution
from adventofcode.util.data_util import to_lines


class Manual:
    def __init__(self, line: str):
        segments = line.split(' ')
        self.goal = [(x == '#') for x in list(segments.pop(0).replace('[', '').replace(']', ''))]
        self.joltages = [int(x) for x in segments.pop().replace('{', '').replace('}', '').split(',')]
        self.buttons = []
        for button in segments:
            self.buttons.append(tuple(int(x) for x in button.replace('(', '').replace(')', '').split(',')))


class Solution(BaseSolution):

    def part1(self, input: str) -> int:
        manual = self.parse_input(input)
        button_presses = 0
        for entry in manual:
            combos = self.find_button_combinations(entry)
            for combo in combos:
                if self.apply_combo(combo, entry.buttons, entry.goal):
                    button_presses += len(combo)
                    break
        return button_presses


    def part2(self, input: str) -> int:
        return 0


    def parse_input(self, input: str) -> list[Manual]:
        manual = []
        for line in to_lines(input):
            manual.append(Manual(line))
        return manual


    def find_button_combinations(self, manual_entry: Manual):
        combos = []
        # find all the combinations
        button_nums = [i for i in range(len(manual_entry.buttons))]
        for i in range(1, len(button_nums)+1):
            combos.extend(combinations(button_nums, r=i))
        # weed out obviously invalid combos
        reqd_buttons = self.find_reqd_buttons(manual_entry)
        if len(reqd_buttons) > 0:
            for req in reqd_buttons:
                keepers = [combo for combo in combos if req in combo]
                combos = keepers
        return combos


    def find_reqd_buttons(self, manual_entry: Manual):
        req = set()
        for i, value in enumerate(manual_entry.goal):
            if value: # if a value is true, we're gonna have to initialize it with a button press
                relevant_buttons = []
                for j in range(len(manual_entry.buttons)):
                    if i in manual_entry.buttons[j]:
                        relevant_buttons.append(j)
                if len(relevant_buttons) == 1:
                    req.add(relevant_buttons[0])
        return req


    def apply_combo(self, combo, buttons, goal):
        board = [False for i in range(len(goal))]
        for buttonpush in combo:
            button = buttons[buttonpush]
            for value in button:
                board[value] = not board[value]
        return board == goal
