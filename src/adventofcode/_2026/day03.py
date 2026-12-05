from adventofcode.model.base_solution import BaseSolution
from adventofcode.util.data_util import to_lines
import numpy as np


class Solution(BaseSolution):
    def part1(self, input: str) -> int:
        squares = 0
        lines = to_lines(input)

        for line_idx, line in enumerate(lines):
            # find all the trees in this line
            trees = list()
            for tree_num, tree in enumerate(line):
                if tree == "#":
                    trees.append(tree_num)
            # for each tree...
            for treeA_idx, treeA in enumerate(trees):
                # and for each of the subsequent trees in its line...
                for treeB in trees[treeA_idx+1:]:
                    # calculate the side length using these two trees
                    offset = treeB - treeA
                    # and check to see if the other two corners are trees
                    bottom_idx = line_idx + offset
                    if bottom_idx < len(lines):
                        bottom_line = lines[bottom_idx]
                        if bottom_line[treeA] == "#" and bottom_line[treeB] == "#":
                            squares += 1
        return squares


    def part2(self, input: str) -> int:
        return 0
