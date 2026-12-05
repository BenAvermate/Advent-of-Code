"""Solution template; each part receives the complete input as a string."""

from typing import TypeAlias
from util.parser import parse_split
import re
from tqdm import tqdm


Answer: TypeAlias = int | str

class Micowave:
    def __init__(self):
        self.screen = 0

    def press(self, button: str):
        if re.match(r"\[\d\]", button):
            self.__append(int(button[1]))
        elif re.match(r"\[\*\d\]", button):
            self.__multiply(int(button[2]))
        elif re.match(r"\[\/\d\]", button):
            self.__divide(int(button[2]))
        elif re.match(r"\[\d\->\d\]", button):
            old, new = int(button[1]), int(button[4])
            self.__replace(old, new)
        elif re.match(r"\[oct\]", button):
            self.__octal()
        elif re.match(r"\[bksp\]", button):
            self.__backspace()

    def clear(self):
        self.screen = 0

    def print(self):
        return self.screen


    def __append(self, nr : int):
        self.screen = self.screen * 10 + nr

    def __multiply(self, nr: int):
        self.screen *= nr

    def __divide(self, nr: int):
        self.screen //= nr

    def __replace(self, old: int, new: int):
        str_screen = str(self.screen)
        str_screen = str_screen.replace(str(old), str(new))
        self.screen = int(str_screen)

    def __octal(self):
        self.screen = int(oct(self.screen)[2:])

    def __backspace(self):
        str_screen = str(self.screen)
        str_screen = str_screen[:-1]
        self.screen = int(str_screen) if str_screen else 0



########################
######## Part 1 ########
########################
def part1(input_data: str) -> Answer:
    buttons = list(parse_split(input_data, " "))
    microwave = Micowave()

    possibilities = set()

    for button1 in tqdm(buttons, desc="Processing button1", position=0):
        for button2 in tqdm(buttons, desc="Processing button2", position=1, leave=False):
            for button3 in tqdm(buttons, desc="Processing button3", position=2, leave=False):
                microwave.press(button1)
                microwave.press(button2)
                microwave.press(button3)
                possibilities.add(microwave.print())
                microwave.clear()

    return sum(possibilities)

########################
######## Part 2 ########
########################
def part2(input_data: str) -> Answer:
    raise NotImplementedError
