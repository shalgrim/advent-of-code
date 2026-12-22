import itertools

from coding_puzzle_tools import read_input_text

ORDER = "roygbv"
VALUES = {c: i for i, c in enumerate(ORDER)}


def modulo_subtraction(frum: int, to: int, mod: int) -> int:
    if (intermediate := to - frum) > 0:
        return intermediate
    return intermediate + mod


def main(program: str):
    return sum(
        modulo_subtraction(VALUES[prev_char], VALUES[next_char], len(ORDER))
        for prev_char, next_char in itertools.pairwise("r" + program)
    )


if __name__ == "__main__":
    print(main(read_input_text(__file__)))
