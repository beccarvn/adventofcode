from adventofcode.util.test_util import run_test

year = 2026
day = 3

def test_part1_real():
    answer = run_test(year, day, 1)
    assert answer == 327

def test_part2_real():
    pass
    # answer = run_test(year, day, 2)
    # assert answer == 6271

def test_part1_testdata():
    assert run_test(year, day, 1, filename="input.1.1") == 1
    assert run_test(year, day, 1, filename="input.1.2") == 1
    assert run_test(year, day, 1, filename="input.1.3") == 2
    assert run_test(year, day, 1, filename="input.1.4") == 5
    assert run_test(year, day, 1, filename="input.1.5") == 30

def test_part2_testdata():
    pass