import file_tools
import re
import itertools

class Button:
    def apply(self, number: int) -> int:
        result = self.__apply__(number)
        
        if result < 10000:
            return result
        else:
            return number

    def __apply__(self, number: int):
        raise NotImplementedError()

class AppendButton(Button):
    def __init__(self, text: str):
        super().__init__()

        self.text = str(text)

    def __apply__(self, number):
        return int(str(number) + self.text)

    def __str__(self):
        return f"[{self.text}]"

class MultiplicationButton(Button):
    def __init__(self, value: int):
        super().__init__()

        self.value = value

    def __apply__(self, number):
        return number * self.value

    def __str__(self):
        return f"[*{self.value}]"

class DivisionButton(Button):
    def __init__(self, value: int):
        super().__init__()

        self.value = value

    def __apply__(self, number):
        return number // self.value

    def __str__(self):
        return f"[/{self.value}]"

class ReplacementButton(Button):
    def __init__(self, from_text: str, to_text: str):
        super().__init__()

        self.from_text = str(from_text)
        self.to_text = str(to_text)

    def __apply__(self, number):
        return int(str(number).replace(self.from_text, self.to_text))

    def __str__(self):
        return f"[{self.from_text}->{self.to_text}]"

class OctalButton(Button):
    def __apply__(self, number):
        return int(oct(number)[2:])

    def __str__(self):
        return "[oct]"

class BackspaceButton(Button):
    def __apply__(self, number):
        return number // 10

    def __str__(self):
        return "[bksp]"

BUTTON_REGEX = r"^\[(bksp|oct|([*/]?)(\d+)|(\d)->(\d))\]$"

def parse_buttons():
    puzzle_input = file_tools.get_raw_puzzle_input()
    button_inputs = puzzle_input.split(" ")

    buttons: list[Button] = []

    for button_input in button_inputs:
        button_match = re.match(BUTTON_REGEX, button_input)
        contents, single_operator, single_value, replacement_from, replacement_to = button_match.groups()

        if contents == "oct":
            buttons.append(OctalButton())
        elif contents == "bksp":
            buttons.append(BackspaceButton())
        elif single_value is not None:
            match single_operator:
                case "":
                    buttons.append(AppendButton(single_value))
                case "*":
                    buttons.append(MultiplicationButton(int(single_value)))
                case "/":
                    buttons.append(DivisionButton(int(single_value)))
                case _:
                    raise NotImplementedError()
        elif replacement_from is not None:
            buttons.append(ReplacementButton(replacement_from, replacement_to))
        else:
            raise NotImplementedError()

    return buttons

def part1(buttons: list[Button]):
    possible_values = {0}

    for button_presses in range(1, 4):
        for combination in itertools.product(buttons, repeat=button_presses):
            value = 0

            for button in combination:
                value = button.apply(value)

            possible_values.add(value)

    print(f"Part 1: {sum(possible_values)}")

def part2(buttons: list[Button]):
    possible_values = {0}
    new_values = {0}

    while len(new_values) > 0:
        print(len(possible_values), new_values)
        new_new_values = set() # I am great at variable names

        for value in new_values:
            for button in buttons:
                value_after_button = button.apply(value)
                if value_after_button not in possible_values:
                    possible_values.add(value_after_button)
                    new_new_values.add(value_after_button)

        new_values = new_new_values

    print(f"Part 2: {sum(possible_values)}")



def main():
    buttons = parse_buttons()

    part1(buttons)
    part2(buttons)

if __name__ == "__main__":
    main()
        
        