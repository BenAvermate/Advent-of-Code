"""Solution template; each part receives the complete input as a string."""

from typing import TypeAlias
from util.parser import parse_by_character
from collections import Counter


Answer: TypeAlias = int | str


rainbow = {
    "r": 1,
    "o": 2,
    "y": 3,
    "g": 4,
    "b": 5,
    "v": 6
}


def step_dst(current: int, target: int) -> int:
    return (target - current) % 6 or 6

########################
######## Part 1 ########
########################
def part1(input_data: str) -> Answer:
    instructions = parse_by_character(input_data)
    dst = 0

    current = 1
    for next_step in instructions:
        target = rainbow[next_step]
        dst += step_dst(current, target)
        current = target

    return dst

########################
######## Part 2 ########
########################
def part2(input_data: str) -> Answer:
    instructions = Counter(parse_by_character(input_data))
    dst = sum(count * 6 for count in instructions.values())

    current = rainbow["r"]
    for colour in list(rainbow)[1::-2]:
        if instructions[colour]:
            target = rainbow[colour]
            dst -= step_dst(target, current)
            current = target

    return dst
