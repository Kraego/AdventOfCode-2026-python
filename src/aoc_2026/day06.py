
from pathlib import Path
from collections import deque


def insert_or_add(adjacent: dict, key: int, to_add: set[int]) -> dict:
    adjacent.setdefault(key, set()).update(to_add)
    return adjacent


def create_adjacent_list(lights_text: list[str]) -> dict[int, set[int]]:
    adjacent_list = {}

    for row in lights_text:
        light_from, light_to = row.split("-")
        light_from = int(light_from)
        light_to = [int(x) for x in light_to.split(",")]

        adjacent_list.setdefault(light_from, set()).update(light_to)

        for neighbor in light_to:
            adjacent_list.setdefault(neighbor, set()).add(light_from)

    return adjacent_list


def remove_outer(adjacent_list: dict) -> dict:
    to_remove = {
        key for key, val in adjacent_list.items()
        if len(val) < 4
    }

    return {
        key: {x for x in val if x not in to_remove}
        for key, val in adjacent_list.items()
        if key not in to_remove
    }


def get_distances(adjacent_list, start):
    distances = {start: 0}
    queue = deque([start])

    while queue:
        current = queue.popleft()

        for neighbor in adjacent_list[current]:
            if neighbor not in distances:
                distances[neighbor] = distances[current] + 1
                queue.append(neighbor)

    return distances


def reconstruct_grid(adjacent_list: dict[int, set[int]]) -> dict[int, tuple[int, int]]:
    corners = [
        light for light, neighbors in adjacent_list.items()
        if len(neighbors) == 2
    ]

    if len(corners) != 4:
        raise ValueError(f"Expected 4 corners, found {len(corners)}")

    corner_a = corners[0]
    distances_a = get_distances(adjacent_list, corner_a)

    corner_distances = {
        corner: distances_a[corner]
        for corner in corners if corner != corner_a
    }

    side_length = max(corner_distances.values()) // 2

    adjacent_corners = [
        corner for corner, distance in corner_distances.items()
        if distance == side_length
    ]

    if len(adjacent_corners) != 2:
        raise ValueError("Could not identify adjacent corners")

    corner_b, corner_c = adjacent_corners

    distances_b = get_distances(adjacent_list, corner_b)
    distances_c = get_distances(adjacent_list, corner_c)

    positions = {}

    for light in adjacent_list:
        da = distances_a[light]
        db = distances_b[light]
        dc = distances_c[light]

        x = (da - db + side_length) // 2
        y = (da - dc + side_length) // 2

        positions[light] = (x, y)

    # Verify that every light received a unique coordinate
    if len(set(positions.values())) != len(positions):
        raise ValueError("Duplicate grid coordinates found")

    # Verify that every wire connects adjacent coordinates
    for light, neighbors in adjacent_list.items():
        x, y = positions[light]

        for neighbor in neighbors:
            nx, ny = positions[neighbor]

            if abs(x - nx) + abs(y - ny) != 1:
                raise ValueError(
                    f"Invalid grid connection: {light} -> {neighbor}"
                )

    return positions


def transform_coordinates(positions: dict[int, tuple[int, int]]):
    target1 = (47, 30)
    target2 = (29, 59)
    target3 = (56, 35)

    p1 = positions[1]
    p2 = positions[2]
    p3 = positions[3]

    v2 = (p2[0] - p1[0], p2[1] - p1[1])
    v3 = (p3[0] - p1[0], p3[1] - p1[1])

    transforms = [
        lambda x, y: (x, y),
        lambda x, y: (-x, y),
        lambda x, y: (x, -y),
        lambda x, y: (-x, -y),
        lambda x, y: (y, x),
        lambda x, y: (-y, x),
        lambda x, y: (y, -x),
        lambda x, y: (-y, -x),
    ]

    target_v2 = (
        target2[0] - target1[0],
        target2[1] - target1[1]
    )

    target_v3 = (
        target3[0] - target1[0],
        target3[1] - target1[1]
    )

    for transform in transforms:
        if transform(*v2) == target_v2 and transform(*v3) == target_v3:
            transformed_p1 = transform(*p1)

            offset = (
                target1[0] - transformed_p1[0],
                target1[1] - transformed_p1[1]
            )

            return {
                light: (
                    transform(*position)[0] + offset[0],
                    transform(*position)[1] + offset[1]
                )
                for light, position in positions.items()
            }

    raise ValueError("Could not find a matching orientation")


def main():
    lights_text = (
        Path(__file__).parent / "day06_data.txt"
    ).read_text().strip().splitlines()

    adjacent_list = create_adjacent_list(lights_text)

    # Part 1: work on a copy so the original graph remains intact
    part1_graph = {
        key: set(value)
        for key, value in adjacent_list.items()
    }

    while len(part1_graph) > 1:
        part1_graph = remove_outer(part1_graph)

    print("Part 1:", next(iter(part1_graph)))

    # Part 2: use the complete graph
    grid = reconstruct_grid(adjacent_list)
    coordinates = transform_coordinates(grid)

    print("Part 2:", coordinates[2026])


if __name__ == "__main__":
    main()
