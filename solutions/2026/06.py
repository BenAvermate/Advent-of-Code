"""Solution template; each part receives the complete input as a string."""

from itertools import product
from typing import TypeAlias
from util.parser import parse_by_line
import networkx as nx


Answer: TypeAlias = int | str


def create_graph(nodes: dict[str, list[str]]) -> nx.Graph:
    graph = nx.Graph()
    for node, adj_nodes in nodes.items():
        for adj_node in adj_nodes:
            graph.add_edge(node, adj_node)
    return graph

def node_coordinates(
    graph: nx.Graph,
    anchor_coordinates: dict[str, tuple[int, int]],
    wanted_node: str,
) -> tuple[int, int]:
    distances = dict(nx.all_pairs_shortest_path_length(graph))

    def candidates(
        node: str,
        known_coordinates: dict[str, tuple[int, int]],
    ) -> list[tuple[int, int]]:
        matches = []
        bounds = None
        for anchor, (anchor_x, anchor_y) in known_coordinates.items():
            distance = distances[anchor][node]
            candidate_bounds = (
                anchor_x - distance,
                anchor_x + distance,
                anchor_y - distance,
                anchor_y + distance,
            )
            if bounds is None:
                bounds = candidate_bounds
            else:
                bounds = (
                    max(bounds[0], candidate_bounds[0]),
                    min(bounds[1], candidate_bounds[1]),
                    max(bounds[2], candidate_bounds[2]),
                    min(bounds[3], candidate_bounds[3]),
                )

        assert bounds is not None
        for x in range(bounds[0], bounds[1] + 1):
            for y in range(bounds[2], bounds[3] + 1):
                if all(
                    abs(x - known_coordinates[anchor][0]) + abs(y - known_coordinates[anchor][1])
                    == distances[anchor][node]
                    for anchor in known_coordinates
                ):
                    matches.append((x, y))
        return matches

    corners = [node for node in graph if graph.degree[node] == 2]
    if len(corners) != 4:
        raise ValueError(f"Expected four corners, found {corners}")

    corner_candidates = {
        corner: candidates(corner, anchor_coordinates)
        for corner in corners
    }

    corner_coordinates = []
    for candidate_coordinates in product(*(corner_candidates[corner] for corner in corners)):
        if all(
            abs(x1 - x2) + abs(y1 - y2) == distances[corner_1][corner_2]
            for index, (corner_1, (x1, y1)) in enumerate(zip(corners, candidate_coordinates))
            for corner_2, (x2, y2) in zip(corners[index + 1 :], candidate_coordinates[index + 1 :])
        ):
            corner_coordinates.append(dict(zip(corners, candidate_coordinates)))

    if len(corner_coordinates) != 1:
        raise ValueError(f"Could not uniquely locate grid corners: {corner_coordinates}")

    coordinates = dict(anchor_coordinates)
    coordinates.update(corner_coordinates[0])
    target_matches = candidates(wanted_node, coordinates)

    if len(target_matches) != 1:
        raise ValueError(f"Node {wanted_node} has ambiguous coordinates: {target_matches}")
    return target_matches[0]


########################
######## Part 1 ########
########################
def part1(input_data: str) -> Answer:
    nodes = {node: adj_nodes.split(",") for line in parse_by_line(input_data) for node, adj_nodes in [line.split("-")]}

    graph = create_graph(nodes)

    return nx.center(graph)

########################
######## Part 2 ########
########################
def part2(input_data: str) -> Answer:
    known_coordinates = {
        "1": (47,30),
        "2": (29,59),
        "3": (56,35)
    }
    wanted_node = "2026"

    # test coordinates
    # known_coordinates = {
    #     "1": (11,20),
    #     "2": (10,22),
    #     "3": (12,20)
    # }
    # wanted_node = "7"

    nodes = {node: adj_nodes.split(",") for line in parse_by_line(input_data) for node, adj_nodes in [line.split("-")]}

    graph = create_graph(nodes)

    coordinates = node_coordinates(graph, known_coordinates, wanted_node)

    return coordinates