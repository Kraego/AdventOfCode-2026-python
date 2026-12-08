from dataclasses import dataclass
from pathlib import Path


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


def parse_instructions(instructions_text : list[str]) -> dict[str, Instruction]:
    instructions = {}

    for instruction in instructions_text:
        splits = instruction.split(" ")
        coord = None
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

        instructions[point] = instr

    return instructions


def find_shovel(instructions: dict[str, Instruction], current: Instruction) -> Instruction:
    if current.coord:
        return current
    else:
        if current.between:
            a = find_shovel(instructions, instructions[current.between[0]])
            b = find_shovel(instructions, instructions[current.between[1]])
            return Instruction(coord =Coordinate(
                (a.coord.x + b.coord.x) // 2,
                (a.coord.y + b.coord.y) // 2))
        elif current.from_Point:
            p = find_shovel(instructions, instructions[current.from_Point])
            return Instruction(coord = p.coord + current.offset)


def main():
    instructions_text = (
        Path(__file__).parent / "day07_data.txt"
    ).read_text().strip().splitlines()

    instructions = parse_instructions(instructions_text)
    start = instructions["SHOVEL"]

    location = find_shovel(instructions, start)
    print(location.coord)


if __name__ == "__main__":
    main()
