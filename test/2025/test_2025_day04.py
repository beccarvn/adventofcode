from adventofcode.util.test_util import run_test

year = 2025
day = 4

def test_part1_real():
    answer = run_test(year, day, 1)
    assert answer == 1457


def test_part1_test_data():
    input = """
..@@.@@@@.
@@@.@.@.@@
@@@@@.@.@@
@.@@@@..@.
@@.@@@@.@@
.@@@@@@@.@
.@.@.@.@@@
@.@@@.@@@@
.@@@@@@@@.
@.@.@@@.@."""
    answer = run_test(year, day, 1, data=input)
    assert answer == 13

def test_part2_real():
    answer = run_test(year, day, 2)
    assert answer == 8310