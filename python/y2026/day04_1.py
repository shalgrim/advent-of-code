import math

from coding_puzzle_tools import read_input_lines


def is_good_set(s: set) -> bool:
    return len(s) == 1 or (len(s) == 2 and "?" in s)


def calc_shortest_instruction_sequence(line: str) -> int:
    unique_charset = set(line)
    unique_charset.discard("?")
    num_unique_chars = len(unique_charset)
    if num_unique_chars == 0:
        return 1
    for n in range(num_unique_chars, len(line)):
        slices = [line[i * n : (i + 1) * n] for i in range(math.ceil(len(line) / n))]
        slice_size = len(slices[0])
        sets = []
        for i in range(slice_size):
            sets.append({slice[i] for slice in slices if len(slice) > i})
        if all(is_good_set(s) for s in sets):
            return n

    return len(line)


def main(lines) -> int:
    return sum(calc_shortest_instruction_sequence(line) for line in lines)


if __name__ == "__main__":
    print(main(read_input_lines(__file__)))
