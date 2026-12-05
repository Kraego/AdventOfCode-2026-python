from collections import Counter
from math import prod
from pathlib import Path

IDS = []  # [57, 57, 55, 57, 76, 78, 57, 45, 43, 78, 43, 76, 43, 78, 57, 45, 57, 76, 43, 43, 76]


# Part 1
def top_three_product(ids: list[int]) -> int:
    return prod(uid for uid, _ in Counter(ids).most_common(3))


# Part 2
def least_three_product(ids: list[int]) -> int:
    return prod(uid for uid, _ in Counter(ids).most_common()[-3:])


def main() -> None:
    with open(Path(__file__).parent / "day01_data.txt") as f:
        IDS.extend(int(line.strip()) for line in f)

    print(top_three_product(IDS))
    print(least_three_product(IDS))


if __name__ == "__main__":
    main()
