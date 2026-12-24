from pathlib import Path

import pytest
from y2026.day03_1 import main
# from y2026.day03_2 import main as main2

REPO_ROOT = Path(__file__).parents[3]
DATA_DIR = REPO_ROOT / "data" / "2026"


@pytest.fixture
def data_file_test_1():
    return (DATA_DIR / "test03_1.txt").read_text().splitlines()


@pytest.fixture
def data_file_test_2():
    return (DATA_DIR / "test03_2.txt").read_text().splitlines()


@pytest.fixture
def data_file_test_3():
    return (DATA_DIR / "test03_3.txt").read_text().splitlines()


@pytest.fixture
def data_file_test_4():
    return (DATA_DIR / "test03_4.txt").read_text().splitlines()


@pytest.fixture
def data_file():
    return (DATA_DIR / "input03.txt").read_text().splitlines()


# TO LEARN: There has to be a better way of organizing these. In two ways; verbosity then also getting clear indication of first test to break
def test_part1(
    data_file_test_1, data_file_test_2, data_file_test_3, data_file_test_4, data_file
):
    # assert main(data_file_test_1) == 1
    # assert main(data_file_test_2) == 1
    # assert main(data_file_test_3) == 1
    assert main(data_file_test_4) == 1
    # assert main(data_file) == 39288496


# def test_part2(data_file_test, data_file):
#     assert main2(data_file_test) == 193050
#     assert main2(data_file) == 102181716
