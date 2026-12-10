from adventofcode.util.test_util import run_test

year = 2026
day = 5

def test_part1_real():
    answer = run_test(year, day, 1)
    assert answer == 23444


def test_part2_real():
    answer = run_test(year, day, 2)
    assert answer == 40914088
