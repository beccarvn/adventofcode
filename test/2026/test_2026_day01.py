from adventofcode.util.test_util import run_test

year = 2026
day = 1

""" Test part 1 of the solution against the real input file. """
def test_part1_real():
    answer = run_test(year, day, 1)
    assert answer == 76923790

""" Test part 2 of the solution against the real input file. """
def test_part2_real():
    answer = run_test(year, day, 2)
    assert answer == 117046800
