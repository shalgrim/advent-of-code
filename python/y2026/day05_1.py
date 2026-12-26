import itertools

from coding_puzzle_tools import read_input_text


def run_instruction(instruction: str, existing: str) -> str:
    if "->" in instruction:
        replacee, replacer = instruction[1:-1].split("->")
        return existing.replace(replacee, replacer)
    if "*" in instruction:
        return str(int(existing) * int(instruction[2:-1]))
    if "/" in instruction:
        return str(int(existing) // int(instruction[2:-1]))
    if instruction == "[oct]":
        return str(int(oct(int(existing))[2:]))
    if instruction == "[bksp]":
        return "0" if len(existing) == 1 else existing[:-1]
    return instruction[1:-1] if existing == "0" else existing + instruction[1:-1]


def run_program(instructions: tuple[str, ...]) -> int:
    output = "0"
    for instruction in instructions:
        output = run_instruction(instruction, output)
    return int(output)


def main(text: str) -> int:
    instructions = text.split()
    results = {0}
    for num_presses in range(1, 4):
        results.update(
            {
                run_program(combo)
                for combo in itertools.product(instructions, repeat=num_presses)
            }
        )

    return sum(results)


if __name__ == "__main__":
    print(main(read_input_text(__file__)))
