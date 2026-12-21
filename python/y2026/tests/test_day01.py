import pytest
from y2026.day01_1 import main


@pytest.fixture
def test_file_01():
    with open("../data/2026/test01.txt") as f:
        return [line.strip() for line in f.readlines()]


def test_part1(test_file_01):
    assert main(test_file_01) == 186276
