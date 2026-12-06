from adventofcode.util.test_util import run_test

year = 2026
day = 3

def test_part1_real():
    answer = run_test(year, day, 1)
    assert answer == 327

def test_part2_real():
    answer = run_test(year, day, 2)
    assert answer == 1242

def test_part1_testdata():
    part=1
    assert run_test(year, day, part, filename="input.1") == 1
    assert run_test(year, day, part, filename="input.2") == 1
    assert run_test(year, day, part, filename="input.3") == 2
    assert run_test(year, day, part, filename="input.4") == 5
    assert run_test(year, day, part, filename="input.5") == 30

def test_part2_testdata():
    part=2
    assert run_test(year, day, part, filename="input.1") == 1
    assert run_test(year, day, part, filename="input.6") == 1
    assert run_test(year, day, part, filename="input.2") == 5
    assert run_test(year, day, part, filename="input.4") == 6
    assert run_test(year, day, part, filename="input.7") == 6
    assert run_test(year, day, part, filename="input.8") == 196
