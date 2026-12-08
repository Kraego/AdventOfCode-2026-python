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



def generate_password_optimized(seed: str, start: int, pw_len: int) -> str:
    seed_len = len(seed)

    def char_at(pos: int) -> str:
        # Trace the character backwards until it belongs to the seed.
        while pos >= seed_len:
            # Find the smallest step k for which the generated
            # string contains position pos.
            low, high = 1, 1

            while seed_len + high * (high + 1) // 2 <= pos:
                high *= 2

            while low < high:
                mid = (low + high) // 2
                length = seed_len + mid * (mid + 1) // 2

                if length > pos:
                    high = mid
                else:
                    low = mid + 1

            k = low

            # First position appended during step k.
            block_start = seed_len + (k - 1) * k // 2

            # Map the position to its source position.
            pos = 2 * k - 2 - (pos - block_start)

        return seed[pos]

    return "".join(char_at(i) for i in range(start - 1, start - 1 + pw_len))


def main():
    password_text = (
        Path(__file__).parent / "day08_data.txt"
    ).read_text().strip().splitlines()

    seed = password_text[0].split("Seed: ")[1]
    password_start = int(password_text[1].split("Password start: ")[1])
    password_len = int(password_text[2].split("Password length: ")[1])

    # part 1
    password = generate_password(seed, password_start, password_len)
    print(password)

    # part 2
    offset = 100000000000000
    password = generate_password_optimized(seed, password_start + offset, password_len)
    print(password)


if __name__ == "__main__":
    main()
