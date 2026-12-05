"""Solution template; each part receives the complete input as a string."""

from typing import TypeAlias
from collections import deque
from itertools import product
import re


Answer: TypeAlias = int | str


class Microwave:
    def __init__(self, screen: int = 0):
        self.screen = screen

    def press(self, button: str) -> None:
        if re.fullmatch(r"\[\d\]", button):
            self.__append(int(button[1]))
        elif re.fullmatch(r"\[\*\d\]", button):
            self.__multiply(int(button[2]))
        elif re.fullmatch(r"\[\/\d\]", button):
            self.__divide(int(button[2]))
        elif re.fullmatch(r"\[\d\->\d\]", button):
            old, new = int(button[1]), int(button[4])
            self.__replace(old, new)
        elif re.fullmatch(r"\[oct\]", button):
            self.__octal()
        elif re.fullmatch(r"\[bksp\]", button):
            self.__backspace()
        else:
            raise ValueError(f"Unknown button: {button}")

    def clear(self) -> None:
        self.screen = 0

    def print_screen(self) -> int:
        return self.screen


    def __append(self, nr : int) -> None:
        next = self.screen * 10 + nr
        if next <= 9999:
            self.screen = next

    def __multiply(self, nr: int) -> None:
        next = self.screen * nr
        if next <= 9999:
            self.screen = next

    def __divide(self, nr: int) -> None:
        self.screen //= nr

    def __replace(self, old: int, new: int) -> None:
        str_screen = str(self.screen)
        str_screen = str_screen.replace(str(old), str(new))
        self.screen = int(str_screen)

    def __octal(self) -> None:
        next = int(oct(self.screen)[2:])
        if next <= 9999:
            self.screen = next

    def __backspace(self) -> None:
        str_screen = str(self.screen)
        str_screen = str_screen[:-1]
        self.screen = int(str_screen) if str_screen else 0


def next_screen(screen: int, button: str) -> int:
    microwave = Microwave(screen)
    microwave.press(button)
    return microwave.print_screen()

########################
######## Part 1 ########
########################
def part1(input_data: str) -> Answer:
    buttons = input_data.split()

    possibilities = set()

    for sequence in product(buttons, repeat=3):
        screen = 0
        for button in sequence:
            screen = next_screen(screen, button)
        possibilities.add(screen)

    return sum(possibilities)

########################
######## Part 2 ########
########################
def part2(input_data: str) -> Answer:
    buttons = input_data.split()

    seen = {0}
    queue = deque([0])

    while queue:
        current_screen = queue.popleft()

        for button in buttons:
            result_screen = next_screen(current_screen, button)

            if result_screen not in seen:
                seen.add(result_screen)
                # print(f"New: {current_screen} {button} -> {result_screen}")
                queue.append(result_screen)

    return sum(seen)
