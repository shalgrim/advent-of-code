import itertools
from collections import defaultdict

from coding_puzzle_tools import read_input_lines

from y2026.day03_1 import get_tree_points


def main(lines: list[str]) -> int:
    tree_points = get_tree_points(lines)
    vectors = defaultdict(list)
    for point_pair in itertools.combinations(tree_points, 2):
        p0, p1 = sorted(point_pair)
        vector = p1[0] - p0[0], p1[1] - p0[1]
        vectors[vector].append((p0, p1))

    squares = set()

    for vector, pairs in vectors.items():
        reverse_vector1 = vector[1], -vector[0]
        reverse_vector2 = -vector[1], vector[0]
        for pair1, pair2 in itertools.combinations(pairs, 2):
            sorted_candidate = tuple(sorted([pair1[0], pair1[1], pair2[0], pair2[1]]))

            # debugging block for example 16
            # if sorted_candidate in [
            #     ((0, 2), (1, 4), (2, 1), (3, 3)),
            #     ((0, 2), (2, 0), (2, 4), (4, 2)),
            #     ((1, 1), (1, 4), (4, 1), (4, 4)),
            #     ((1, 2), (2, 0), (3, 3), (4, 1)),
            #     ((2, 1), (3, 0), (3, 2), (4, 1)),
            # ]:
            #     print("here")

            if (pair2[0][0] - pair1[0][0], pair2[0][1] - pair1[0][1]) in [
                reverse_vector1,
                reverse_vector2,
            ]:
                squares.add(sorted_candidate)
    return len(squares)


if __name__ == "__main__":
    print(main(read_input_lines(__file__)))
