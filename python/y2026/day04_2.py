from coding_puzzle_tools import read_input_lines
from y2026.day04_1 import calc_shortest_instruction_sequence


def main(lines) -> int:
    actual_barcode = "".join(lines)
    return calc_shortest_instruction_sequence(actual_barcode)


if __name__ == "__main__":
    print(main(read_input_lines(__file__)))
