import operator
from pathlib import Path
from dataclasses import dataclass


class ButtonOperation:
    operator: int
    operation: str

    def __init__(self, operator : int, operation : str):
        self.operator = operator

        if operation not in ["*", "/", "->", "oct", "bkso", None]:
            raise Exception(f"invalid operation '{operation}' given")


    def apply(self, input : int) -> int:
        if self.operation == "*":
            return self.operator * input
        elif self.operator == "/":
            return input / self.operator
        elif self.operator == "->":
            return input
        elif self.operator == "oct":
            return int(oct(input))
        elif self.operator == "bksp":
            return str(input)[:-1]
        elif self.operator == None:
            return input


def main():
    buttons_text = (Path(__file__).parent / "day05_data.txt").read_text().strip().split(" ")
    print(buttons_text)

    for button_text in buttons_text:
        button_text.replace["["]


if __name__ == "__main__":
    main()
