"""Solution template; each part receives the complete input as a string."""

from typing import TypeAlias
from util.parser import parse_by_paragraph, parse_to_coordinates
from heapq import heapify, heappop, heappush
from collections import deque
from math import prod


Answer: TypeAlias = int | str

DIR = {
    "N": -1j,
    "E": 1,
    "S": 1j,
    "W": -1
}


def find_shelter(grid: dict[complex,str], start: complex) -> int:
    queue = deque([(start, 0)])
    visited = {start}

    while queue:
        coord, dist = queue.popleft()
        for d in DIR.values():
            neighbour = coord + d
            cell = grid.get(neighbour)
            if cell in {"#", "@"}:
                continue
            if cell == "S":
                return dist + 1
            if neighbour not in visited:
                visited.add(neighbour)
                queue.append((neighbour, dist + 1))

    raise LookupError("No path found!")

def find_shelter_broadcast(grid: dict[complex,str], starts: frozenset[complex]) -> int:
    max_x = max(int(coord.real) for coord in grid)
    max_y = max(int(coord.imag) for coord in grid)
    walkable = {
        complex(x, y)
        for y in range(max_y + 1)
        for x in range(max_x + 1)
        if grid.get(complex(x, y)) != "#"
    }
    moves = {
        coord: tuple(
            neighbour if neighbour in walkable else coord
            for neighbour in (coord + d for d in DIR.values())
        )
        for coord in walkable
    }

    shelters = {coord for coord in walkable if grid.get(coord) == "S"}
    shelter_distances = {coord: 0 for coord in shelters}
    queue = deque(shelter_distances)
    while queue:
        coord = queue.popleft()
        for neighbour in moves[coord]:
            if neighbour not in shelter_distances:
                shelter_distances[neighbour] = shelter_distances[coord] + 1
                queue.append(neighbour)

    def heuristic(coords: frozenset[complex]) -> int:
        return max(shelter_distances[coord] for coord in coords)

    tiebreaker = 0
    queue = [(heuristic(starts), tiebreaker, 0, starts)]
    heapify(queue)
    best_instructions = {starts: 0}

    while len(queue):
        _, _, instructions, coords = heappop(queue)
        if instructions != best_instructions[coords]:
            continue

        if coords == shelters:
            return instructions

        for direction in range(len(DIR)):
            new_coords = frozenset(moves[coord][direction] for coord in coords)
            new_instructions = instructions + 1
            if new_instructions >= best_instructions.get(new_coords, float("inf")):
                continue
            best_instructions[new_coords] = new_instructions
            tiebreaker += 1
            heappush(
                queue,
                (
                    new_instructions + heuristic(new_coords),
                    tiebreaker,
                    new_instructions,
                    new_coords,
                ),
            )

    raise LookupError("No path found!")

########################
######## Part 1 ########
########################
def part1(input_data: str) -> Answer:
    regions = [parse_to_coordinates(grid,".") for grid in parse_by_paragraph(input_data)]
    robots = [[coord for coord, value in region.items() if value == "@"]
              for region in regions]
    path_lengths = [sum([find_shelter(region, robot)
                    for robot in region_robots])
                    for region, region_robots in zip(regions, robots)
                    ]
    return prod(path_lengths)

########################
######## Part 2 ########
########################
def part2(input_data: str) -> Answer:
    regions = [parse_to_coordinates(grid,".") for grid in parse_by_paragraph(input_data)]
    robots = [[coord for coord, value in region.items() if value == "@"]
              for region in regions]
    path_lengths = [find_shelter_broadcast(region, frozenset(region_robots))
                    for region, region_robots in zip(regions, robots)]
    return prod(path_lengths)
