from adventofcode.util.test_util import run_test
import pytest

year = 2015
day = 1

def test_part1_real():
    answer = run_test(year, day, 1)
    assert answer == 280


def test_part2_real():
    answer = run_test(year, day, 2)
    assert answer == 1797