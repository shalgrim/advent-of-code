from pathlib import Path

import pytest
from y2026.day03_1 import main
# from y2026.day03_2 import main as main2

REPO_ROOT = Path(__file__).parents[3]
DATA_DIR = REPO_ROOT / "data" / "2026"


@pytest.fixture
def data_file_test_1():
    return (DATA_DIR / "test03_01.txt").read_text().splitlines()


@pytest.fixture
def data_file_test_2():
    return (DATA_DIR / "test03_02.txt").read_text().splitlines()


@pytest.fixture
def data_file_test_3():
    return (DATA_DIR / "test03_03.txt").read_text().splitlines()


@pytest.fixture
def data_file_test_4():
    return (DATA_DIR / "test03_04.txt").read_text().splitlines()


@pytest.fixture
def data_file_test_5():
    return (DATA_DIR / "test03_05.txt").read_text().splitlines()


@pytest.fixture
def data_file_test_6():
    return (DATA_DIR / "test03_06.txt").read_text().splitlines()


@pytest.fixture
def data_file_test_7():
    return (DATA_DIR / "test03_07.txt").read_text().splitlines()


@pytest.fixture
def data_file_test_8():
    return (DATA_DIR / "test03_08.txt").read_text().splitlines()


@pytest.fixture
def data_file_test_9():
    return (DATA_DIR / "test03_09.txt").read_text().splitlines()


@pytest.fixture
def data_file_test_10():
    return (DATA_DIR / "test03_10.txt").read_text().splitlines()


@pytest.fixture
def data_file():
    return (DATA_DIR / "input03.txt").read_text().splitlines()


# TO LEARN: There has to be a better way of organizing these. In two ways; verbosity then also getting clear indication of first test to break
def test_part1(
    data_file_test_1,
    data_file_test_2,
    data_file_test_3,
    data_file_test_4,
    data_file_test_5,
    data_file_test_6,
    data_file_test_7,
    data_file_test_8,
    data_file_test_9,
    data_file_test_10,
    data_file,
):
    assert main(data_file_test_1) == 1
    assert main(data_file_test_2) == 1
    assert main(data_file_test_3) == 1
    assert main(data_file_test_4) == 1
    assert main(data_file_test_5) == 2
    assert main(data_file_test_6) == 2
    assert main(data_file_test_7) == 2
    assert main(data_file_test_8) == 2
    assert main(data_file_test_9) == 5
    assert main(data_file_test_10) == 30
    assert main(data_file) == 361


# def test_part2(data_file_test, data_file):
#     assert main2(data_file_test) == 193050
#     assert main2(data_file) == 102181716
