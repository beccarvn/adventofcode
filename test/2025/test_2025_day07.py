from adventofcode.util.test_util import run_test

year = 2025
day = 7

def test_part1_real():
    answer = run_test(year, day, 1)
    assert answer == 1579


def test_part2_real():
    answer = run_test(year, day, 2)
    assert answer == 13418215871354