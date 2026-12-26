import itertools
from collections import defaultdict
from typing import NamedTuple

from coding_puzzle_tools import read_input_lines, Point


from y2026.day03_1 import get_tree_points


class Vector(NamedTuple):
    dx: int
    dy: int

    @staticmethod
    def from_points(point1: Point, point2: Point) -> Vector:
        return Vector(point2.x - point1.x, point2.y - point1.y)

    def rotate_cw(self) -> Vector:
        return Vector(-self.dy, self.dx)

    def rotate_ccw(self) -> Vector:
        return Vector(self.dy, -self.dx)


def main(lines: list[str]) -> int:
    tree_points = get_tree_points(lines)

    # organize each pair of trees by vector
    vectors = defaultdict(list)
    for point_pair in itertools.combinations(tree_points, 2):
        # sorting makes it so our vectors' dx will always be >=0
        p0, p1 = sorted(point_pair)
        vector = Vector.from_points(p0, p1)
        vectors[vector].append((p0, p1))

    # TO LEARN: I use this to dedup but there's probably a smarter way to count
    # once
    squares = set()

    for vector, edges in vectors.items():
        # TO LEARN: There's got to be a smarter way to do this
        # especially since I know I'll never have a negative x for my vectors
        for edge_a, edge_b in itertools.combinations(edges, 2):
            point_a1, point_a2 = edge_a
            point_b1, point_b2 = edge_b

            # Pair up the "first" point from each pair to see if they equal one
            # of the connecting legs in the square
            if Vector.from_points(point_a1, point_b1) in [
                vector.rotate_ccw(),
                vector.rotate_cw(),
            ]:
                # TO LEARN: abstract this
                sorted_candidate = tuple(
                    sorted([point_a1, point_a2, point_b1, point_b2])
                )
                squares.add(sorted_candidate)
    return len(squares)


if __name__ == "__main__":
    print(main(read_input_lines(__file__)))
