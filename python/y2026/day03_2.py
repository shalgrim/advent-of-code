import itertools
import math
from collections import Counter, defaultdict

from coding_puzzle_tools import read_input_lines, manhattan_distance
from tqdm import tqdm


def main(lines: list[str]) -> int:
    tree_points = {
        (x, y)
        for y, line in enumerate(lines)
        for x, char in enumerate(line)
        if char == "#"
    }
    vectors = defaultdict(list)
    for point_pair in itertools.combinations(tree_points, 2):
        p0, p1 = sorted(point_pair)
        vector = p1[0] - p0[0], p1[1] - p0[1]
        vectors[vector].append((p0, p1))

    squares = set()

    for vector, pairs in vectors.items():
        # distance = abs(vector[0]) + abs(vector[1])
        reverse_vector1 = vector[1], -vector[0]
        reverse_vector2 = -vector[1], vector[0]
        for pair1, pair2 in itertools.combinations(pairs, 2):
            ## example 16 answer i think:
            # (0, 2), (1, 4), (2, 1), (3, 3)
            # (0, 2), (2, 0), (2, 4), (4, 2)
            # (1, 1), (1, 4), (4, 1), (4, 4)
            # (1, 2), (2, 0), (3, 3), (4, 1)
            # (2, 1), (3, 0), (3, 2), (4, 1)
            sorted_candidate = tuple(sorted([pair1[0], pair1[1], pair2[0], pair2[1]]))
            if sorted_candidate in [
                ((0, 2), (1, 4), (2, 1), (3, 3)),
                ((0, 2), (2, 0), (2, 4), (4, 2)),
                ((1, 1), (1, 4), (4, 1), (4, 4)),
                ((1, 2), (2, 0), (3, 3), (4, 1)),
                ((2, 1), (3, 0), (3, 2), (4, 1)),
            ]:
                print("here")
            if (pair2[0][0] - pair1[0][0], pair2[0][1] - pair1[0][1]) in [
                reverse_vector1,
                reverse_vector2,
            ]:
                squares.add(sorted_candidate)
    return len(squares)


# Idea to speed up:
# Categorize every pair of points by vector
# Group them by vector
# For each vector, look at each pair of pairs
# If the distance between like the first point in each vector is also the same distance as the vector then that's a square
# But you have to be careful not to double-count that when you look at the "inverse" vector
def main_old(lines: list[str]) -> int:
    tree_points = {
        (x, y)
        for y, line in enumerate(lines)
        for x, char in enumerate(line)
        if char == "#"
    }

    squares = set()
    expected_length = math.comb(len(tree_points), 4)
    for candidate in tqdm(
        itertools.combinations(tree_points, 4), total=expected_length
    ):
        sorted_candidate = tuple(sorted(candidate))
        distances = [
            manhattan_distance(p1, p2)
            for p1, p2 in itertools.combinations(sorted_candidate, 2)
        ]
        distance_counter = Counter(distances)
        if 6 in distance_counter.values():
            squares.add(sorted_candidate)
            continue
        if 4 not in distance_counter.values() or 2 not in distance_counter.values():
            continue

        p0, p1, p2, p3 = sorted_candidate
        first_vector = p1[0] - p0[0], p1[1] - p0[1]
        second_vector = p2[0] - p0[0], p2[1] - p0[1]
        third_vector = p3[0] - p2[0], p3[1] - p2[1]
        fourth_vector = p3[0] - p1[0], p3[1] - p1[1]
        if first_vector == third_vector:
            if second_vector == fourth_vector:
                if (
                    manhattan_distance(p1, p0)
                    == manhattan_distance(p2, p0)
                    == manhattan_distance(p3, p2)
                    == manhattan_distance(p3, p1)
                ):
                    squares.add(sorted_candidate)

    return len(squares)


if __name__ == "__main__":
    print(main(read_input_lines(__file__)))
