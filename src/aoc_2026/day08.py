from pathlib import Path


def generate_password(seed: str, start: int, pw_len: int) -> str:
    current = seed
    step = 1

    # generate long enough
    while len(current) < (start + pw_len):
        to_append = ((current[step - 1:])[:step])[::-1]
        current += to_append
        step += 1

    return current[start-1:start-1+pw_len]


def main():
    password_text = (
        Path(__file__).parent / "day08_data.txt"
    ).read_text().strip().splitlines()

    seed = password_text[0].split("Seed: ")[1]
    password_start = int(password_text[1].split("Password start: ")[1])
    password_len = int(password_text[2].split("Password length: ")[1])

    password = generate_password(seed, password_start, password_len)
    print(password)


if __name__ == "__main__":
    main()
