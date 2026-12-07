from adventofcode.util.test_util import run_test
import pytest

year = 2025
day = 2

def test_part1_real():
    answer = run_test(year, day, 1)
    assert answer == 31839939622


def test_part2_real():
    answer = run_test(year, day, 2)
    assert answer == 41662374059