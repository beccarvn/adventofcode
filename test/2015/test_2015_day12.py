from adventofcode.util.test_util import run_test

year = 2015
day = 12

def test_part1_real():
    answer = run_test(year, day, 1)
    assert answer == 191164


def test_part2_real():
    answer = run_test(year, day, 2)
    assert answer == 87842


def test_part2_test_data():
    part = 2
    assert 4 == run_test(year, day, part, data='[1,{"c":"red","b":2},3]')
    assert 6 == run_test(year, day, part, data="[1,2,3]")
    assert 0 == run_test(year, day, part, data='{"d":"red","e":[1,2,3,4],"f":5}')
    assert 6 == run_test(year, day, part, data='[1,"red",5]')