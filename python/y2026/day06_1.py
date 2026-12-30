from collections import defaultdict
from timeit import default_number

from coding_puzzle_tools import read_input_lines


# TO LEARN: Can I make this a dataclass?
class Node:
    def __init__(self, value: int, connections: list[int]):
        self.value = value
        self.connections = set(connections)


def main(lines: list[str]) -> int:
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
    nodes = {}
    for line in lines:
        lhs, rhs = line.split("-")
        val = int(lhs)
        connections = [int(r) for r in rhs.split(",")]
        nodes[val] = Node(val, connections)

    # make sure it's bidirectional
    for node_id, node in nodes.values():
        for connection_id in node.connections:
            nodes[connection_id].connections.add(node_id)

    # now find one with two connections
    for node_id, node in nodes.values():
        if len(node.connections) == 2:
            break

    # find the length of one side
    side_length = 0
    while True:
        side_length += 1
        lens = [len(conn.connections) for conn in node.connections]
        min_len = min(lens)
        # oh fuck I'm not tracking, thi sis just really poorly organized


if __name__ == "__main__":
    print(main(read_input_lines(__file__)))
