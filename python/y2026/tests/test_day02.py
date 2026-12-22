from pathlib import Path

import pytest
from y2026.day02_1 import main

# from y2026.day01_2 import main as main2

REPO_ROOT = Path(__file__).parents[3]
DATA_DIR = REPO_ROOT / "data" / "2026"


@pytest.fixture
def data_file():
    return (DATA_DIR / "input02.txt").read_text().strip()


@pytest.mark.parametrize(
    "test_input, expected",
    [("obbvb", 16), ("roygbv", 11), ("vbgyor", 30), ("vvvvvv", 35)],
)
def test_part1_examples(test_input, expected, data_file):
    assert main(test_input) == expected


def test_part1(data_file):
    assert main(data_file) == 3625


# def test_part2(data_file):
#     assert main2(data_file_test) == 193050
#     assert main2(data_file) == 102181716
