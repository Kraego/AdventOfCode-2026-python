import re
from pathlib import Path
import itertools

class ButtonOperation:
    operator: int
    operation: str
    operator2: int

    def __init__(self, operator : int | None, operation : str, operator_2 : int = None):
        if operation not in ["*", "/", "->", "oct", "bksp", '']:
            raise Exception(f"invalid operation '{operation}' given")

        self.operator = operator
        self.operation = operation
        self.operator2 = operator_2


    def __str__(self) -> str:
        return "".join([
            f"[{self.operation}] " if self.operation else  "",
            f"[{self.operator}] " if self.operator else "",
            f"[{self.operator2}]" if self.operator2 else  ""
        ])


    def apply(self, display : int) -> int:
        if self.operation == "*":
            return self.operator * display
        elif self.operation == "/":
            return int(display / self.operator)
        elif self.operation == "->":
            return  int(str(display).replace(self.operator, self.operator2))
        elif self.operation == "oct":
            return int(oct(display)[2:])
        elif self.operation == "bksp":
            input_str = str(display)
            if len(input_str) > 1:
                return int(input_str[:-1])
            else:
                return 0
        elif self.operation == '':
            return int(f"{display}{self.operator}")


def main():
    buttons_text = (Path(__file__).parent / "day05_data.txt").read_text().strip().split(" ")
    print(f"Buttons: {buttons_text}\n")

    buttons = list()

    # read in buttons
    for button_text in buttons_text:
        operand_matches = re.findall(r"(\d+)", button_text)

        if len(operand_matches) == 1:
            button_text = button_text.replace(operand_matches[0], "")
            buttons.append(ButtonOperation(int(operand_matches[0]), button_text[1:-1]))
        elif len(operand_matches) == 2:
            from_nbr = operand_matches[0]
            to_nbr = operand_matches[1]
            button_text = button_text.replace(from_nbr, "").replace(to_nbr, "")
            buttons.append(ButtonOperation(operand_matches[0], button_text[1:-1], operand_matches[1]))

        else:
            buttons.append(ButtonOperation(None, button_text[1:-1]))

    all_displayed = set()
    displayed = 0

    for presses in range(1,4):
        button_combos = itertools.product(buttons, repeat=presses)
        button_combos = [x for x in button_combos if x[0].operation == ''] # start with number

        for button_combo in button_combos:
            displayed = 0

            for button in button_combo:
                print(f"{displayed}: {button} ")
                displayed = button.apply(displayed)
            print(f" = {displayed}")
            all_displayed.add(displayed)
            print('\n')

    print(sum(all_displayed))



if __name__ == "__main__":
    main()
