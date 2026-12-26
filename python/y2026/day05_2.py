import itertools
from copy import copy
from functools import cache

from coding_puzzle_tools import read_input_text


@cache
def run_instruction(instruction: str, existing: str) -> str:
    if "->" in instruction:
        replacee, replacer = instruction[1:-1].split("->")
        pre_answer = existing.replace(replacee, replacer)
    elif "*" in instruction:
        pre_answer = str(int(existing) * int(instruction[2:-1]))
    elif "/" in instruction:
        pre_answer = str(int(existing) // int(instruction[2:-1]))
    elif instruction == "[oct]":
        pre_answer = str(int(oct(int(existing))[2:]))
    elif instruction == "[bksp]":
        pre_answer = "0" if len(existing) == 1 else existing[:-1]
    else:
        pre_answer = (
            instruction[1:-1] if existing == "0" else existing + instruction[1:-1]
        )
    return pre_answer if len(pre_answer) <= 4 else existing


@cache
def run_program_recursive(instructions: tuple[str, ...], existing="0") -> int:
    if not instructions:
        return int(existing)
    new_output = run_instruction(instructions[0], existing)
    return int(run_program_recursive(instructions[1:], new_output))


def main(text: str) -> int:
    instructions = text.split()
    seen = {"0"}
    frontier = {"0"}

    while frontier:
        found = set()
        for frontier_value in frontier:
            for instruction in instructions:
                found.add(run_instruction(instruction, frontier_value))
        seen |= frontier
        frontier = found - seen

    return sum([int(s) for s in seen])


if __name__ == "__main__":
    print(main(read_input_text(__file__)))
