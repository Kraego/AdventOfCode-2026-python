import re
from pathlib import Path
import itertools


class ButtonOperation:
    def __init__(
        self,
        operator: int | None,
        operation: str,
        operator_2: int | None = None
    ):
        self.operator = operator
        self.operation = operation
        self.operator2 = operator_2


    def __str__(self) -> str:
        return "".join([
            f"[{self.operation}] " if self.operation else  "",
            f"[{self.operator}] " if self.operator else "",
            f"[{self.operator2}]" if self.operator2 else  ""
        ])
    

    def apply(self, display: int) -> int:
        if self.operation == "*":
            result = display * self.operator

        elif self.operation == "/":
            result = display // self.operator

        elif self.operation == "->":
            result = int(
                str(display).replace(
                    str(self.operator),
                    str(self.operator2)
                )
            )

        elif self.operation == "oct":
            result = int(oct(display)[2:])

        elif self.operation == "bksp":
            result = display // 10

        elif self.operation == "":
            result = int(f"{display if display != 0 else ''}{self.operator}")

        else:
            raise ValueError(f"Unknown operation: {self.operation}")

        # The microwave does nothing if the result
        # would exceed four digits.
        return result if result < 10000 else display


def find_all_reachable(buttons):
    visited = {0}
    queue = [0]

    while queue:
        display = queue.pop()

        for button in buttons:
            new_display = button.apply(display)

            if new_display not in visited:
                visited.add(new_display)
                queue.append(new_display)

    return visited


def main():
    buttons_text = (Path(__file__).parent / "day05_data.txt").read_text().strip().split(" ")
    print(f"Buttons: {buttons_text}\n")

    buttons = []

    for button_text in buttons_text:
        operand_matches = re.findall(r"(\d+)", button_text)

        if len(operand_matches) == 1:
            button_text = button_text.replace(operand_matches[0], "")
            buttons.append(
                ButtonOperation(
                    int(operand_matches[0]),
                    button_text[1:-1]
                )
            )

        elif len(operand_matches) == 2:
            from_nbr, to_nbr = operand_matches
            button_text = button_text.replace(from_nbr, "")
            button_text = button_text.replace(to_nbr, "")

            buttons.append(
                ButtonOperation(
                    int(from_nbr),
                    button_text[1:-1],
                    int(to_nbr)
                )
            )

        else:
            buttons.append(
                ButtonOperation(None, button_text[1:-1])
            )

    all_displayed = find_all_reachable(buttons)

    print(f"{sum(all_displayed)}\n")



if __name__ == "__main__":
    main()
