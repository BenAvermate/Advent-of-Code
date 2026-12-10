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
    tiebreaker = 0
    queue = [(0, tiebreaker, start)]
    heapify(queue)
    visited = set()

    while len(queue):
        dist, _, coord = heappop(queue)

        visited.add(coord)

        for d in DIR.values():
            neighbour = coord + d
            if neighbour in grid.keys():
                if grid[neighbour] == "S":
                    return dist + 1
                if grid[neighbour] == "#":
                    continue
                if grid[neighbour] == "@":
                    continue
                
            if neighbour not in visited:
                tiebreaker += 1
                heappush(queue, (dist + 1, tiebreaker, coord + d))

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

    shelter_distances = {
        coord: 0 for coord in walkable if grid.get(coord) == "S"
    }
    queue = deque(shelter_distances)
    while queue:
        coord = queue.popleft()
        for d in DIR.values():
            neighbour = coord + d
            if neighbour in walkable and neighbour not in shelter_distances:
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

        if all(grid.get(coord) == "S" for coord in coords):
            return instructions

        for d in DIR.values():
            new_coords = frozenset(
                coord if grid.get(coord + d) == "#" else coord + d
                for coord in coords
            )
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
