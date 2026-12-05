
from pathlib import Path
from dataclasses import dataclass

"""
   Count the number of squares in a given tree map.

    * Check each # occurrence to count the squares formed by trees.
    * if it is a square -> store it in the square list (containing coordinates of the square) if not already stored
    * Count the stored squares to get the total number of squares.
    
    A   B
    #+++#
    +++++
    #+++#
    C   D

"""

@dataclass(frozen=True)
class Coordinate:
    x: int
    y: int


@dataclass(frozen=True)
class Square:
    A: Coordinate
    B: Coordinate
    C: Coordinate
    D: Coordinate


def find_squares(tree_map: list[str], candidate: Coordinate) -> set[Square]:
    A = candidate
    squares = set()

    height = len(tree_map)
    width = len(tree_map[0])

    # Find all possible B coordinates
    Bs = [
        Coordinate(x, y)
        for y, row in enumerate(tree_map)
        for x, char in enumerate(row)
        if char == "#" and (x, y) != (A.x, A.y)
    ]

    # Check all possible B coordinates
    for B in Bs:
        dx = B.x - A.x
        dy = B.y - A.y

        # Rotate A -> B by 90 degrees in both directions
        for sign in (-1, 1):
            C = Coordinate(
                A.x - sign * dy,
                A.y + sign * dx
            )

            D = Coordinate(
                B.x - sign * dy,
                B.y + sign * dx
            )

            # Check boundaries
            if not (
                0 <= C.x < width
                and 0 <= C.y < height
                and 0 <= D.x < width
                and 0 <= D.y < height
            ):
                continue

            # Check whether C and D are trees
            if tree_map[C.y][C.x] == "#" and tree_map[D.y][D.x] == "#":
                squares.add(Square(A, B, C, D))

    return squares


def square_count(tree_map: list[str]) -> int:
    all_squares = set()

    for y, line in enumerate(tree_map):
        for x, char in enumerate(line):
            if char == "#":
                squares = find_squares(tree_map, Coordinate(x, y))

                for square in squares:
                    corners = frozenset({
                        (square.A.x, square.A.y),
                        (square.B.x, square.B.y),
                        (square.C.x, square.C.y),
                        (square.D.x, square.D.y),
                    })
                    all_squares.add(corners)

    return len(all_squares)


def main():
    forest = (Path(__file__).parent / "day03_data.txt").read_text().strip().splitlines()
    count = square_count(forest)
    print(count)

if __name__ == "__main__":
    main()
