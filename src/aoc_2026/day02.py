from pathlib import Path
from collections import Counter
from itertools import permutations

WAYPOINTS = "roygbv"


def get_distance(target: int, position: int, waypoints: str) -> int:
    # same waypoint again means a full lap
    distance = (target - position) % len(waypoints) or len(waypoints)
    return distance


def count_distance(waypoints: str, program: str) -> int:
    position, total = 0, 0

    for code in program:
        target = waypoints.index(code)
        total += get_distance(target, position, waypoints)
        position = target
    return total


def count_distance_max(waypoints: str, program: str) -> int:
    # equal instructions are grouped (a repeat is always a full lap), so only
    # the order of the distinct waypoints needs to be searched
    counts = Counter(program)
    best = 0

    for order in permutations(counts):
        position, total = 0, 0
        for code in order:
            target = waypoints.index(code)
            total += get_distance(target, position, waypoints)
            total += (counts[code] - 1) * len(waypoints)
            position = target
        best = max(best, total)

    return best


def main():
    program = (Path(__file__).parent / "day02_data.txt").read_text().strip()
#    program = "groovyyoyo"

    print(count_distance(WAYPOINTS, program))
    print(count_distance_max(WAYPOINTS, program))


if __name__ == "__main__":
    main()
