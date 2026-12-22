from enum import IntEnum

from coding_puzzle_tools import InputMode, read_input

ORDER = "roygbv"


class Waypoints(IntEnum):
    """TO LEARN: There should be some way to turn each char into an int and subtract"""

    R = 0
    O = 1  # noqa E741
    Y = 2
    G = 3
    B = 4
    V = 5


VALUES = {c: i for i, c in enumerate(ORDER)}


def circular_subtract(frum: int, to: int, mod=6) -> int:
    if to > frum:
        return to - frum
    if to == frum:
        return mod
    return mod - (frum - to)


def main(program: str):
    answer = 0
    prev_char = "r"

    # TO LEARN: There's a way to grab pairs, maybe itertools?
    for next_char in program:
        # TO LEARN: There's got to be a way to do a circular subtraction that makes more sense
        answer += circular_subtract(VALUES[prev_char], VALUES[next_char])
        prev_char = next_char
    return answer


if __name__ == "__main__":
    # TO LEARN: Now I have a yellow typing squiggle because I'm sending in str or list[str] to str
    # but there's some way to make it discriminate based on mode, right?
    print(main(read_input(mode=InputMode.TEXT)))
