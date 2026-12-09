from adventofcode.util.test_util import run_test

year = 2026
day = 6

def test_part1_real():
    answer = run_test(year, day, 1)
    assert answer == '854'


def test_part1_test_data():
    input = "7-8\n6-9,8\n1-4,6\n5-7,6,2\n9-2,4\n3-1\n8-3"
    answer = run_test(year, day, 1, data=input)
    assert answer == '6'


# def test_part2_real():
#     answer = run_test(year, day, 2)
#     assert answer == 1846
