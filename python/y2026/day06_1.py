from coding_puzzle_tools import read_input_lines


def main(lines: list[str]) -> str:
    """Thinking:
    Create each Node
    It has a value
    And 2-4 connections to other nodes
    Assume it's a square
    Find length of side by starting from a Node with two connections
    Take either of its connections
    Then from each node take the _other_ connection that leads to a Node with three connections
    Until you find one with two connections
    That's the size
    Then you can find the middle connector on that side
    And follow from there to every connector that has four connections...except oh no you can get lost at that point
    """


if __name__ == "__main__":
    print(main(read_input_lines(__file__)))
