"""Solution template; each part receives the complete input as a string."""

from typing import TypeAlias
from util.parser import parse_by_paragraph, parse_to_coordinates
from heapq import heapify, heappop, heappush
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
    raise NotImplementedError
