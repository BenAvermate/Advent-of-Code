"""Solution template; each part receives the complete input as a string."""

from typing import TypeAlias
from util.parser import parse_by_line

import re
from re import Match
from fractions import Fraction


Answer: TypeAlias = int | str

# Add one location equation to the solved system.
def add_equation(pivots, matrix, x, y):
    # Drop zero terms.
    matrix = {
        index: Fraction(coefficient)
        for index, coefficient in matrix.items()
        if coefficient
    }

    matrix, x, y = reduce_equation(
        pivots,
        matrix, Fraction(x), Fraction(y)
    )

    # No variables left means either a duplicate or a contradiction.
    if not matrix:
        if x or y:
            raise ValueError("Equation error")
        return

    # Make the first remaining variable the next pivot.
    pivot = next(iter(matrix))
    factor = matrix[pivot]

    # Scale the equation so its pivot coefficient is one.
    matrix = {
        index: coefficient/factor
        for index, coefficient in matrix.items()
    }

    # Store the reduced equation for later substitutions.
    pivots[pivot] = (matrix, x / factor, y / factor)

def reduce_equation(pivots, matrix, x, y):
    # Substitute every pivot that appears in this equation.
    for pivot, (other, dx, dy) in pivots.items():
        if pivot not in matrix:
            continue

        factor = matrix[pivot]

        # Subtract the pivot equation, removing its variable from the matrix.
        for index, coefficient in other.items():
            matrix[index] = matrix.get(index, 0) - factor * coefficient

            if matrix[index] == 0:
                del matrix[index]

        # Apply the same substitution to both coordinate constants.
        x -= factor * dx
        y -= factor * dy

    return matrix, x, y

def parse_location(location_instructions: list[tuple[str, str]], location: str) -> None:
    # time for linear algebra
    pivots = {}

    for loc, instruction in location_instructions:
        # LOC is at X,Y
        instruction_match = re.fullmatch(r"at (\d+),(\d+)", instruction)
        if instruction_match:
            instruction_match: Match[str]
            x, y = instruction_match.groups()
            add_equation(pivots, {loc: 1}, x, y)

        # LOC is +/-X,+/-Y from LOC
        instruction_match = re.fullmatch(r"([\+-]\d+),([\+-]\d+) from ([A-Z]+)", instruction)
        if instruction_match:
            instruction_match: Match[str]
            dx, dy, rel_loc = instruction_match.groups()
            matrix = {loc: 1}
            matrix[rel_loc] = matrix.get(rel_loc, 0) - 1
            add_equation(pivots, matrix, dx, dy)

        # LOC is between LOC and LOC
        instruction_match = re.fullmatch(r"between ([A-Z]+) and ([A-Z]+)", instruction)
        if instruction_match:
            instruction_match: Match[str]
            loc_a, loc_b = instruction_match.groups()
            matrix = {loc: 2}
            matrix[loc_a] = matrix.get(loc_a, 0) - 1
            matrix[loc_b] = matrix.get(loc_b, 0) - 1
            add_equation(pivots, matrix, 0, 0)

    remainder, x, y = reduce_equation(
        pivots,
        {location: Fraction(1)}, Fraction(0), Fraction(0)
    )

    # A remaining variable means the requested location uniquely determined.
    if remainder:
        raise ValueError(f"For {location} the system is undetermined")

    return (int(-x), int(-y))


# def parse_location(location_instructions: dict[str,tuple[int,int]], location: str = "SHOVEL") -> None:
#     # print(f"Getting {location} coordinates")
#     if not location in location_instructions.keys():
#         raise ValueError(f"Unknown location: {location}")

#     # LOC is at X,Y
#     instruction_match = re.fullmatch(r"at (\d+),(\d+)", location_instructions[location])
#     if instruction_match:
#         instruction_match: Match[str]
#         x, y = instruction_match.groups()

#         return (int(x), int(y))

#     # LOC is +/-X,+/-Y from LOC
#     instruction_match = re.fullmatch(r"([\+-]\d+),([\+-]\d+) from ([A-Z]+)", location_instructions[location])
#     if instruction_match:
#         instruction_match: Match[str]
#         dx, dy, rel_loc = instruction_match.groups()
#         x, y = parse_location(location_instructions, rel_loc)

#         return (x + int(dx), y + int(dy))

#     # LOC is between LOC and LOC
#     instruction_match = re.fullmatch(r"between ([A-Z]+) and ([A-Z]+)", location_instructions[location])
#     if instruction_match:
#         instruction_match: Match[str]
#         loc_a, loc_b = instruction_match.groups()
#         x_a, y_a = parse_location(location_instructions, loc_a)
#         x_b, y_b = parse_location(location_instructions, loc_b)

#         return ( (x_a + x_b) // 2, (y_a + y_b) // 2 )


#     raise ValueError(f"Not a valid location format: {location}")

########################
######## Part 1 ########
########################
def part1(input_data: str) -> Answer:
    # locations_instructions = parse_by_line(input_data)
    # locations_instructions = {loc: instruction for loc_instruction in locations_instructions for loc,_ , instruction in [loc_instruction.split(" ",2)]}

    # return parse_location(locations_instructions)

    locations_instructions = parse_by_line(input_data)
    locations_instructions = [
        (loc, instruction)
        for loc_instruction in locations_instructions
        for loc, _, instruction in [loc_instruction.split(" ", 2)]
    ]

    return parse_location(locations_instructions, "SHOVEL")

########################
######## Part 2 ########
########################
def part2(input_data: str) -> Answer:
    locations_instructions = parse_by_line(input_data)
    locations_instructions = [
        (loc, instruction)
        for loc_instruction in locations_instructions
        for loc, _, instruction in [loc_instruction.split(" ", 2)]
    ]

    return parse_location(locations_instructions, "X")
