from adventofcode.util.test_util import run_test

year = 2026
day = 2

def test_part1_real():
    answer = run_test(year, day, 1)
    assert answer == 3865

def test_part2_real():
    answer = run_test(year, day, 2)
    assert answer == 6271

def test_part1_testdata():
    assert run_test(year, day, 1, data="roygbv") == 11
    assert run_test(year, day, 1, data="vbgyor") == 30
    assert run_test(year, day, 1, data="vvvvvv") == 35

def test_part2_testdata():
    assert run_test(year, day, 2, data="vrvbvg") == 33
    assert run_test(year, day, 2, data="groovyyoyo") == 55
    assert run_test(year, day, 2, data="roygbvroygbvroygbv") == 103
