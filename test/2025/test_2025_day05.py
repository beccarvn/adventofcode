from adventofcode.util.test_util import run_test

year = 2025
day = 5

def test_part1_real():
    answer = run_test(year, day, 1)
    assert answer == 681


def test_part2_real():
    answer = run_test(year, day, 2)
    assert answer == 348820208020395