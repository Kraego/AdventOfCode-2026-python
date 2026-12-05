from ast import Tuple
from pathlib import Path
from dataclasses import dataclass
from readline import set_completer_delims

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


def find_squares(tree_map : list[str], candidate : Coordinate) -> set[Square]:
    row = tree_map[candidate.y]
    A = candidate
    B = None
    C = None
    D = None
    Cs = []
    squares = set()

    for x, c in enumerate(row[candidate.x:]):
        if x > 0 and c == "#":
            B = Coordinate(x + candidate.x, candidate.y)
            break
            
    if B == None:
        return set()

    line_A_C = [x[candidate.x] for x in tree_map[candidate.y:]]
    
    # check all possible C's
    for y in [y for y, c in enumerate(line_A_C) if c == "#"]:
        Cs.append(Coordinate(candidate.x, candidate.y + y))

    if len(Cs) == 0:
        return set()

    for C in Cs:
        line_C_D = [x for x in tree_map[C.y]]   

        if line_C_D[B.x] == "#":
            D = Coordinate(B.x, C.y)
        else:
            continue
        squares.add(Square(A,B,C,D))

    return squares


def square_count(tree_map : list[str]) -> int:
    all_squares = set()

    for y, line in enumerate(tree_map):
        # check all possible A's
        for x in [x for x, c in enumerate(line) if c == "#"]:
            squares = find_squares(tree_map, Coordinate(x,y))
            if squares:
                all_squares.update(squares)

    return len(all_squares)
        


def main():
    forest = (Path(__file__).parent / "day03_data.txt").read_text().strip().split()
    count = square_count(forest)
    print(count)

if __name__ == "__main__":
    main()
