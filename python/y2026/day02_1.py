import itertools

from coding_puzzle_tools import InputMode, read_input

ORDER = "roygbv"

VALUES = {c: i for i, c in enumerate(ORDER)}


def modulo_subtraction(frum: int, to: int, mod: int) -> int:
    if (intermediate := to - frum) > 0:
        return intermediate
    return intermediate + 6


def main(program: str):
    return sum(
        modulo_subtraction(VALUES[prev_char], VALUES[next_char], 6)
        for prev_char, next_char in itertools.pairwise("r" + program)
    )


if __name__ == "__main__":
    # TO LEARN: Now I have a yellow typing squiggle because I'm sending in str or list[str] to str
    # but there's some way to make it discriminate based on mode, right?
    print(main(read_input(mode=InputMode.TEXT)))
