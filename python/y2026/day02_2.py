from collections import Counter

from coding_puzzle_tools import read_input_text
from y2026.day02_1 import ORDER, VALUES, modulo_subtraction


def main(program: str) -> int:
    longest_order = ORDER[0] + ORDER[1:][::-1]
    counts = Counter(program)

    answer = counts["r"] * len(ORDER)
    answer += sum((counts[c] - 1) * len(ORDER) for c in longest_order[1:] if counts[c])
    prev_char = "r"
    for c in longest_order[1:]:
        if counts[c]:
            answer += modulo_subtraction(VALUES[prev_char], VALUES[c], 6)
            prev_char = c

    return answer


if __name__ == "__main__":
    print(main(read_input_text(__file__)))
