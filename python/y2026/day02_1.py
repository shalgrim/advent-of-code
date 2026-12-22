from enum import IntEnum

from coding_puzzle_tools import InputMode, read_input

ORDER = "roygbv"


class Waypoints(IntEnum):
    """TO LEARN: There should be some way to turn each char into an int and subtract"""

    R = 0
    O = 1  # TO LEARN: How do I turn off the ruff check E741 ambiguous variable name here?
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
    prev_char = None

    # TO LEARN: There's a way to grab pairs, maybe itertools?
    prev_char = program[-1]
    for c in program[-2::-1]:
        # TO LEARN: There's got to be a way to do a circular subtraction that makes more sense
        answer += circular_subtract(VALUES[c], VALUES[prev_char])
        prev_char = c
    if program[0] == "r":
        answer += 6
    else:
        answer += VALUES[program[0]]
    return answer


if __name__ == "__main__":
    # TO LEARN: Now I have a yellow typing squiggle because I'm sending in str or list[str] to str
    # but there's some way to make it discriminate based on mode, right?
    print(main(read_input(mode=InputMode.TEXT)))
