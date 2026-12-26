from pathlib import Path

import pytest
from y2026.day04_1 import calc_shortest_instruction_sequence, main
from y2026.day04_2 import main as main2

REPO_ROOT = Path(__file__).parents[3]
DATA_DIR = REPO_ROOT / "data" / "2026"


def test_calc_shortest_instruction_sequence():
    assert calc_shortest_instruction_sequence("rgbrgbrgbr") == 3
    assert calc_shortest_instruction_sequence("?rv") == 2
    assert calc_shortest_instruction_sequence("o??v???y") == 5
    assert calc_shortest_instruction_sequence("??bg?v??") == 4
    assert calc_shortest_instruction_sequence("??b?????") == 1
    assert calc_shortest_instruction_sequence("???") == 1


@pytest.fixture
def data_file_test():
    return (DATA_DIR / "test04.txt").read_text().splitlines()


@pytest.fixture
def data_file_test_2():
    return (DATA_DIR / "test04_2.txt").read_text().splitlines()


@pytest.fixture
def data_file():
    return (DATA_DIR / "input04.txt").read_text().splitlines()


def test_part1(data_file_test, data_file):
    assert main(data_file_test) == 16
    assert main(data_file) == 7947


def test_part2(data_file_test_2, data_file):
    assert main2(data_file_test_2) == 16
    assert main2(data_file) == 1759
