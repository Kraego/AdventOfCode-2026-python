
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

    row = tree_map[candidate.y]
    A = candidate
    squares = set()

    # Find all possible B coordinates to the right of A
    Bs = []

    for x, c in enumerate(row[candidate.x + 1:], start=candidate.x + 1):
        if c == "#":
            Bs.append(Coordinate(x, candidate.y))

    if not Bs:
        return squares

    # Find all possible C coordinates below A
    line_A_C = [
        line[candidate.x]
        for line in tree_map[candidate.y + 1:]
    ]

    Cs = []

    for y, c in enumerate(line_A_C, start=candidate.y + 1):
        if c == "#":
            Cs.append(Coordinate(candidate.x, y))

    # Check all possible B/C combinations
    for B in Bs:
        for C in Cs:

            # A square must have equal width and height
            if B.x - A.x != C.y - A.y:
                continue

            line_C_D = tree_map[C.y]

            if line_C_D[B.x] == "#":
                D = Coordinate(B.x, C.y)
                squares.add(Square(A, B, C, D))

    return squares



def square_count(tree_map: list[str]) -> int:
    all_squares = set()

    for y, line in enumerate(tree_map):

        for x, c in enumerate(line):
            if c == "#":
                squares = find_squares(tree_map, Coordinate(x, y))
                all_squares.update(squares)

    return len(all_squares)


def main():
    forest = (Path(__file__).parent / "day03_data.txt").read_text().strip().splitlines()
    count = square_count(forest)
    print(count)

if __name__ == "__main__":
    main()
