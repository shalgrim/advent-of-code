import itertools
import math
from collections import Counter

from coding_puzzle_tools import read_input_lines, manhattan_distance
from tqdm import tqdm


# Idea to speed up:
# Categorize every pair of points by vector
# Group them by vector
# For each vector, look at each pair of pairs
# If the distance between like the first point in each vector is also the same distance as the vector then that's a square
# But you have to be careful not to double-count that when you look at the "inverse" vector
def main(lines: list[str]) -> int:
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
