from adventofcode.util.test_util import run_test

year = 2015
day = 7

def test_part1_real():
    answer = run_test(year, day, 1)
    assert answer == 16076


def test_part2_real():
    answer = run_test(year, day, 2)
    assert answer == 2797
