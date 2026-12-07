from adventofcode.util.test_util import run_test
import pytest

year = 2015
day = 8

def test_part1_real():
    answer = run_test(year, day, 1)
    assert answer == 1371


def test_part1_testdata():
    part=1
    assert run_test(year, day, part, filename="input.1") == 12


def test_part2_real():
    answer = run_test(year, day, 2)
    assert answer == 2117


def test_part2_testdata():
    part=2
    assert run_test(year, day, part, filename="input.1") == 19
