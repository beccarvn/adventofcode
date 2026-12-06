from adventofcode.model.base_solution import BaseSolution
from adventofcode.util.data_util import to_lines
from collections import namedtuple

class Solution(BaseSolution):

    # yes, this is technically a (y, x) coordinate.
    Tree = namedtuple('Tree', ['line', 'col'])
        

    def part1(self, input: str) -> int:
        lines = to_lines(input)
        squares = self.count_aligned_squares(lines)
        return squares


    def part2(self, input: str) -> int:
        lines = to_lines(input)
        squares = self.count_aligned_squares(lines)
        squares += self.count_offset_squares(lines)
        return squares


    def count_aligned_squares(self, lines) -> int:
        squares = 0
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


    def count_offset_squares(self, lines) -> int:
        squares = 0
        trees = list()

        # first find all of the trees and save their locations
        for line_idx, line in enumerate(lines):
            for col_idx, col in enumerate(line):
                if col == "#":
                    trees.append(self.Tree(line_idx, col_idx))

        for i in range(len(trees)):
            first_tree = trees[i]
            for j in range(i+1, len(trees)):
                second_tree = trees[j]
                line_offset = second_tree.line - first_tree.line
                col_offset = second_tree.col - first_tree.col
                if line_offset > 0 and col_offset > 0:
                    # first and second form a northwest to southeast line that is potentially
                    # part of two squares: one above the line, one below it.
                    if self.check_square(first_tree, second_tree, line_offset, col_offset, lines):
                        squares += 1
        return squares


    def check_square(self, first_tree, second_tree, line_offset, col_offset, lines) -> bool:
        # line/col_offset refer to points at the ends of the horizontal-ish lines in the square.
        # We have to reverse their directions to jump up vertically-ish from one horizontal line to the other
        third = self.Tree(second_tree.line - col_offset, second_tree.col + line_offset)
        fourth = self.Tree(first_tree.line - col_offset, first_tree.col + line_offset)

        # if it's a valid square, the coordinates will be on the grid
        max_line = len(lines)
        max_col = len(lines[0])
        third_is_valid = (0 <= third.line < max_line) \
            and (0 <= third.col < max_col) \
            and lines[third.line][third.col] == "#"
        fourth_is_valid = (0 <= fourth.line < max_line) \
            and (0 <= fourth.col < max_col) \
            and lines[fourth.line][fourth.col] == "#"
        return third_is_valid and fourth_is_valid