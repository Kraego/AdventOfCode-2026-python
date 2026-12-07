
from dataclasses import dataclass
from pathlib import Path

import numpy as np


@dataclass(frozen=True)
class Coordinate:
    x: int
    y: int

    def __sub__(self, other: Coordinate) -> Coordinate:
        if not isinstance(other, Coordinate):
            return NotImplemented
        return Coordinate(self.x - other.x, self.y - other.y)

    def __add__(self, other: Coordinate) -> Coordinate:
        if not isinstance(other, Coordinate):
            return NotImplemented
        return Coordinate(self.x + other.x, self.y + other.y)


@dataclass(frozen=True)
class Instruction:
    coord: Coordinate = None
    offset: Coordinate = None
    between: list[str] = None
    from_Point: str = None


def parse_instructions(instructions_text: list[str]) -> dict[str, list[Instruction]]:
    instructions = {}

    for instruction in instructions_text:
        splits = instruction.split(" ")
        point = splits[0]

        if "is at " in instruction:
            c = splits[3].split(",")
            coord = Coordinate(int(c[0]), int(c[1]))

            instr = Instruction(
                coord=coord,
            )

        elif "is between" in instruction:
            instr = Instruction(
                between=[splits[3], splits[5]]
            )

        elif " from " in instruction:
            c = splits[2].split(",")
            offset = Coordinate(int(c[0]), int(c[1]))

            instr = Instruction(
                from_Point=splits[4],
                offset=offset
            )

        else:
            raise Exception("Invalid instruction")

        # Keep every definition, including repeated point names.
        instructions.setdefault(point, []).append(instr)

    return instructions


def find_shovel(
    instructions: dict[str, list[Instruction]],
    current: str
) -> Instruction:

    # Include points which only occur as references.
    points = set(instructions)

    for definitions in instructions.values():
        for instr in definitions:
            if instr.from_Point:
                points.add(instr.from_Point)

            if instr.between:
                points.update(instr.between)

    points = sorted(points)
    indexes = {point: i for i, point in enumerate(points)}

    equations = []
    values_x = []
    values_y = []

    for point, definitions in instructions.items():
        i = indexes[point]

        for instr in definitions:
            row = np.zeros(len(points))

            if instr.coord is not None:
                # point = (x, y)
                row[i] = 1

                equations.append(row)
                values_x.append(instr.coord.x)
                values_y.append(instr.coord.y)

            elif instr.from_Point:
                # point = from_Point + offset
                j = indexes[instr.from_Point]

                row[i] = 1
                row[j] = -1

                equations.append(row)
                values_x.append(instr.offset.x)
                values_y.append(instr.offset.y)

            elif instr.between:
                # 2 * point = a + b
                a, b = instr.between

                row[i] = 2
                row[indexes[a]] = -1
                row[indexes[b]] = -1

                equations.append(row)
                values_x.append(0)
                values_y.append(0)

    A = np.array(equations)
    bx = np.array(values_x)
    by = np.array(values_y)

    # Solve both coordinate dimensions.
    solution_x, _, rank, _ = np.linalg.lstsq(A, bx, rcond=None)
    solution_y, _, _, _ = np.linalg.lstsq(A, by, rcond=None)

    # Check that all instructions are consistent.
    if not np.allclose(A @ solution_x, bx, atol=1e-6):
        raise ValueError("Inconsistent instructions for x coordinates")

    if not np.allclose(A @ solution_y, by, atol=1e-6):
        raise ValueError("Inconsistent instructions for y coordinates")

    # Check whether the requested point is uniquely determined.
    i = indexes[current]
    target_row = np.zeros(len(points))
    target_row[i] = 1

    new_rank = np.linalg.matrix_rank(
        np.vstack((A, target_row))
    )

    if new_rank != rank:
        raise ValueError(
            f"Coordinates of {current} are not uniquely determined"
        )

    x = solution_x[i]
    y = solution_y[i]

    # Coordinates in this puzzle should be integers.
    if not np.isclose(x, round(x), atol=1e-6):
        raise ValueError(f"Non-integer x coordinate for {current}: {x}")

    if not np.isclose(y, round(y), atol=1e-6):
        raise ValueError(f"Non-integer y coordinate for {current}: {y}")

    return Instruction(
        coord=Coordinate(round(x), round(y))
    )


def main():
    instructions_text = (
        Path(__file__).parent / "day07_data.txt"
    ).read_text().strip().splitlines()

    instructions = parse_instructions(instructions_text)

    # Part 1
    location = find_shovel(instructions, "SHOVEL")
    print(location.coord)

    # Part 2
    location = find_shovel(instructions, "X")
    print(location.coord)


if __name__ == "__main__":
    main()
