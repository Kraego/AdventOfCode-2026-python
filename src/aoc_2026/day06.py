from pathlib import Path

def insert_or_add(adjacent: dict, key: int, to_add: set[int]) -> dict:
    if key in adjacent:
        adjacent[key] += to_add
    else:
        adjacent[key] = to_add

    return adjacent


def create_adjacent_list(lights_text : str) -> dict:
    adjacent_list = dict()

    for row in lights_text:
        splits = row.split("-")
        light_from = splits[0]
        light_to = splits[1].split(",")   
        # add from to
        adjacent_list = insert_or_add(adjacent_list, light_from, light_to)
        # add to from
        for to in light_to:
            adjacent_list = insert_or_add(adjacent_list, to, [light_from])

    return adjacent_list


def remove_outer(adjacent_list : dict) -> dict:
    to_remove = {
        key: val
        for key, val in adjacent_list.items()
        if len(val) < 4
    }

    return {
        key: [x for x in val if x not in to_remove.keys()]
        for key, val in adjacent_list.items()
        if key not in to_remove.keys()
    }


def main():
    lights_text = (Path(__file__).parent / "day06_data.txt").read_text().strip().split()
    adjacent_list = create_adjacent_list(lights_text)
    # print(adjacent_list)

    while len(adjacent_list) > 1:
        adjacent_list = remove_outer(adjacent_list)
        # print(adjacent_list)

    print(next(iter(adjacent_list)))


if __name__ == "__main__":
    main()