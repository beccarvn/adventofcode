from adventofcode.util.test_util import run_test

year = 2025
day = 6

def test_part1_real():
    answer = run_test(year, day, 1)
    assert answer == 3968933219902


def test_part2_real():
    answer = run_test(year, day, 2)
    assert answer == 6019576291014