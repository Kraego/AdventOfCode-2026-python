from pathlib import Path


def min_instructions(barcode):
    n = len(barcode)

    for p in range(1, n + 1):
        pattern = {}

        valid = True

        for i, color in enumerate(barcode):
            if color == '?':
                continue

            pos = i % p

            if pos in pattern and pattern[pos] != color:
                valid = False
                break

            pattern[pos] = color

        if valid:
            return p

    return n


def main():
    barcodes = (Path(__file__).parent / "day04_data.txt").read_text().strip().splitlines()
    instruction_count = 0

    for barcode in barcodes:
        instructions = min_instructions(barcode)
        instruction_count += instructions

    print(instruction_count)

    big_barcode = (Path(__file__).parent / "day04_data.txt").read_text().strip().replace("\n","")
    instructions = min_instructions(big_barcode)

    print(instructions)


if __name__ == "__main__":
    main()