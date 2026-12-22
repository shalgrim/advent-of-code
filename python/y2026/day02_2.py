import itertools
from collections import Counter

from coding_puzzle_tools import read_input_text
from y2026.day02_1 import ORDER, VALUES, modulo_subtraction


def main(program: str) -> int:
    longest_order = ORDER[0] + ORDER[1:][::-1]
    counts = Counter(program)

    answer = counts["r"] * len(ORDER)
    answer += sum((counts[c] - 1) * len(ORDER) for c in longest_order[1:] if counts[c])
    present = [c for c in longest_order if counts[c]]
    for c1, c2 in itertools.pairwise(present):
        answer += modulo_subtraction(VALUES[c1], VALUES[c2], 6)

    return answer


if __name__ == "__main__":
    print(main(read_input_text(__file__)))
