from collections import Counter

from coding_puzzle_tools import read_input_text
from y2026.day02_1 import ORDER
from y2026.day02_1 import main as main1


def main(program: str) -> int:
    longest_order = ORDER[0] + ORDER[1:][::-1]
    counts = Counter(program)
    reordered_program = "".join(c * counts[c] for c in longest_order)
    return main1(reordered_program)


if __name__ == "__main__":
    print(main(read_input_text(__file__)))
