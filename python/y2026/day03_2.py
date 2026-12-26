import itertools

from coding_puzzle_tools import Point, Vector, read_input_lines
from y2026.day03_1 import get_tree_points


def main(lines: list[str]) -> int:
    tree_points = get_tree_points(lines)

    answer = 0
    for start, end in itertools.combinations(sorted(tree_points), 2):
        vector = Vector.from_points(start, end)
        if vector.dy > 0:  # To get each square exactly once
            continue
        rotated = vector.rotate_cw()
        new_start = end + rotated
        new_end = start + rotated
        if new_start in tree_points and new_end in tree_points:
            answer += 1

    return answer


if __name__ == "__main__":
    print(main(read_input_lines(__file__)))
