from pathlib import Path

import pytest
from y2026.day06_1 import main

# from y2026.day06_2 import main as main2

REPO_ROOT = Path(__file__).parents[3]
DATA_DIR = REPO_ROOT / "data" / "2026"


@pytest.fixture
def data_file_test():
    return (DATA_DIR / "test06.txt").read_text().splitlines()


@pytest.fixture
def data_file():
    return (DATA_DIR / "input06.txt").read_text().splitlines()


def test_part1(data_file_test, data_file):
    assert main(data_file_test) == 6
    # assert main(data_file) == 27409


# def test_part2(data_file_test, data_file):
#     assert main2(data_file_test) == 35332647
#     assert main2(data_file) == 40426197
