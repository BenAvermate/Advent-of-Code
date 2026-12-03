"""Solution template; each part receives the complete input as a string."""

from typing import TypeAlias
from util.parser import parse_to_coordinates


Answer: TypeAlias = int | str


def calculate_cross_points(p1:complex, p3:complex):
    return complex(p1.real, p3.imag) , complex(p3.real, p1.imag)

########################
######## Part 1 ########
########################
def part1(input_data: str) -> Answer:
    forest: set[complex] = parse_to_coordinates(input_data, ".", coordinates_only=True)

    squares: set[frozenset[complex]] = set()

    for p1 in forest:
        for p3 in forest:
            diag: complex = p1 -p3

            if diag.real == diag.imag and abs(diag) > 0:
                p2, p4 = calculate_cross_points(p1,p3)
                if p2 in forest and p4 in forest:
                    square = set([p1,p2,p3,p4])
                    if not square in squares:
                        squares.add(frozenset((p1, p2, p3, p4)))

    return len(squares)

########################
######## Part 2 ########
########################
def part2(input_data: str) -> Answer:
    forest: set[complex] = parse_to_coordinates(input_data, ".", coordinates_only=True)

    squares: set[frozenset[complex]] = set()

    for p1 in forest:
        for p3 in forest:
            if p1 != p3:
                midpoint = (p1 + p3) / 2
                half_diagonal = (p3 - p1) / 2

                # multiply by complex number to rotate CCW
                p2 = midpoint + half_diagonal * 1j
                p4 = midpoint - half_diagonal * 1j

                if p2 in forest and p4 in forest:
                    squares.add(frozenset((p1, p2, p3, p4)))

    return len(squares)
