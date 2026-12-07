"""Solution template; each part receives the complete input as a string."""

from typing import TypeAlias
from util.parser import parse_by_line

import re
from re import Match


Answer: TypeAlias = int | str

def parse_location(location_instructions: dict[str,tuple[int,int]], location: str = "SHOVEL") -> None:
    # print(f"Getting {location} coordinates")
    if not location in location_instructions.keys():
        raise ValueError(f"Unknown location: {location}")

    # LOC is at X,Y
    instruction_match = re.fullmatch(r"at (\d+),(\d+)", location_instructions[location])
    if instruction_match:
        instruction_match: Match[str]
        x, y = instruction_match.groups()

        return (int(x), int(y))

    # LOC is +/-X,+/-Y from LOC
    instruction_match = re.fullmatch(r"([\+-]\d+),([\+-]\d+) from ([A-Z]+)", location_instructions[location])
    if instruction_match:
        instruction_match: Match[str]
        dx, dy, rel_loc = instruction_match.groups()
        x, y = parse_location(location_instructions, rel_loc)

        return (x + int(dx), y + int(dy))

    # LOC is between LOC and LOC
    instruction_match = re.fullmatch(r"between ([A-Z]+) and ([A-Z]+)", location_instructions[location])
    if instruction_match:
        instruction_match: Match[str]
        loc_a, loc_b = instruction_match.groups()
        x_a, y_a = parse_location(location_instructions, loc_a)
        x_b, y_b = parse_location(location_instructions, loc_b)

        return ( (x_a + x_b) // 2, (y_a + y_b) // 2 )


    raise ValueError(f"Not a valid location format: {location}")

########################
######## Part 1 ########
########################
def part1(input_data: str) -> Answer:
    locations_instructions = parse_by_line(input_data)
    locations_instructions = {loc: instruction for loc_instruction in locations_instructions for loc,_ , instruction in [loc_instruction.split(" ",2)]}

    return parse_location(locations_instructions)

########################
######## Part 2 ########
########################
def part2(input_data: str) -> Answer:
    raise NotImplementedError
