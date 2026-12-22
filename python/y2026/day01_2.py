from collections import Counter
from math import prod

from coding_puzzle_tools import read_input_lines


def main(lines):
    nums = [int(line) for line in lines]
    counts = Counter(nums)
    return prod(element for element, _ in counts.most_common()[-3:])


if __name__ == "__main__":
    print(main(read_input_lines(__file__)))
