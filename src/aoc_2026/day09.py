from pathlib import Path


def main():
    pcb = (
        Path(__file__).parent / "day09_data.txt"
    ).read_text().strip().splitlines()


if __name__ == "__main__":
    main()
