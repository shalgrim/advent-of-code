import itertools
from collections import Counter

from coding_puzzle_tools import read_input_text
from y2026.day02_1 import ORDER, VALUES, modulo_subtraction


def main(program: str) -> int:
    # put colors in order that produces longest path
    longest_order = ORDER[0] + ORDER[1:][::-1]
    counts = Counter(program)
    present = ["r"] + [c for c in longest_order[1:] if counts[c]]

    # count values for repeating colors
    answer = counts["r"] * len(ORDER)
    answer += sum((counts[c] - 1) * len(ORDER) for c in present[1:])

    # add values for transitions from one color to another
    answer += sum(
        modulo_subtraction(VALUES[c1], VALUES[c2], len(ORDER))
        for c1, c2 in itertools.pairwise(present)
    )

    return answer


if __name__ == "__main__":
    print(main(read_input_text(__file__)))
