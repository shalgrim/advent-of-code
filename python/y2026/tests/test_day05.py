from pathlib import Path

import pytest
from y2026.day05_1 import main

# from y2026.day04_2 import main as main2

REPO_ROOT = Path(__file__).parents[3]
DATA_DIR = REPO_ROOT / "data" / "2026"


@pytest.fixture
def data_file_test():
    return (DATA_DIR / "test05.txt").read_text().strip()


@pytest.fixture
def data_file():
    return (DATA_DIR / "input05.txt").read_text().strip()


def test_part1(data_file_test, data_file):
    assert main(data_file_test) == 4268
    assert main(data_file) == 27409


# def test_part2(data_file_test_2, data_file):
#     assert main2(data_file_test_2) == 16
#     assert main2(data_file) == 1759
