from pathlib import Path


def insert_or_add_count(counts: dict, key: int, to_add: int) -> dict:
    if key in counts:
        counts[key] += to_add
    else:
        counts[key] = to_add

    return counts


def main():
    lights_text = (Path(__file__).parent / "day06_data.txt").read_text().strip().split()
    counts = dict()

    for row in lights_text:
        splits = row.split("-")
        light_from = splits[0]
        light_to = splits[1].split(",")

        counts = insert_or_add_count(counts, light_from, len(light_to))

        for to in light_to:
            counts = insert_or_add_count(counts, to, 1)

    print(counts)
    # max connections is the middle
    middle = sorted(counts, key=counts.get, reverse=True)[0]
    print(middle)


if __name__ == "__main__":
    main()