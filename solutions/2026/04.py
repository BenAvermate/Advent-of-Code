"""Solution template; each part receives the complete input as a string."""

from typing import TypeAlias
from util.parser import parse_by_line


Answer: TypeAlias = int | str

colors : set[str] = {
    "r",
    "o",
    "y",
    "g",
    "b",
    "v",
}

def barcode_shortest_instruction(barcode: str) -> int:
    for period in range(1, len(barcode) + 1):
        repeats = True

        for offset in range(period):
            known_characters = {
                character
                # grab the repeats of every position and check if they all match or ?
                for character in barcode[offset::period]
                if character != "?"
            }

            if len(known_characters) > 1:
                repeats = False
                break

        if repeats:
            return period

    return len(barcode)


########################
######## Part 1 ########
########################
def part1(input_data: str) -> Answer:
    barcodes = parse_by_line(input_data)

    instructions = [barcode_shortest_instruction(b) for b in barcodes]

    return sum(instructions)

########################
######## Part 2 ########
########################
def part2(input_data: str) -> Answer:
    raise NotImplementedError
