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
    old_results = {}
    results = {0}
    num_presses = 0
    while results != old_results:
        old_results = copy(results)
        num_presses += 1
        results.update(
            {
                run_program_recursive(combo)
                for combo in itertools.product(instructions, repeat=num_presses)
            }
        )
        print(len(results))
        print(num_presses)
        print(f"{sum(results):,}")

    return sum(results)


if __name__ == "__main__":
    print(main(read_input_text(__file__)))
