"""Solution template; each part receives the complete input as a string."""

from typing import TypeAlias
from util.parser import parse_by_character


Answer: TypeAlias = int | str


rainbow = {
    "r": 1,
    "o": 2,
    "y": 3,
    "g": 4,
    "b": 5,
    "v": 6
}

########################
######## Part 1 ########
########################
def part1(input_data: str) -> Answer:
    instructions = parse_by_character(input_data)
    dst = 0

    current = 1
    for next_step in instructions:
        step = rainbow[next_step] - current

        if step==0:
            dst += 6
        elif step > 0:
            dst += step
        else:
            dst += step + 6

        current = rainbow[next_step]

    return dst

########################
######## Part 2 ########
########################
def part2(input_data: str) -> Answer:
    raise NotImplementedError
