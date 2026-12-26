from pathlib import Path

import pytest
from y2026.day03_1 import main
from y2026.day03_2 import main as main2

REPO_ROOT = Path(__file__).parents[3]
DATA_DIR = REPO_ROOT / "data" / "2026"


@pytest.fixture
def data_file():
    return (DATA_DIR / "input03.txt").read_text().splitlines()


@pytest.mark.parametrize(
    "example_num, expected_output",
    # TO LEARN: These examples ride out so far to the right with the tooling inserting what each thing is
    # how do I get it to break or reduce the tooling noise?
    [
        (1, 1),
        (2, 1),
        (3, 1),
        (4, 1),
        (5, 2),
        (6, 2),
        (7, 2),
        (8, 2),
        (9, 5),
        (10, 30),
    ],
)
def test_part1_examples(example_num, expected_output):
    assert (
        main((DATA_DIR / f"test03_{example_num:02}.txt").read_text().splitlines())
        == expected_output
    )


def test_part1(data_file):
    assert main(data_file) == 361


@pytest.mark.parametrize(
    "example_num, expected_output",
    [
        (1, 1),
        (11, 1),
        (12, 1),
        (13, 1),
        (14, 6),
        (15, 6),
        (16, 5),
        (17, 196),
    ],
)
def test_part2_examples(example_num: int, expected_output: int):
    assert (
        main2((DATA_DIR / f"test03_{example_num:02}.txt").read_text().splitlines())
        == expected_output
    )


def test_part2(data_file):
    assert main2(data_file) == 1880
