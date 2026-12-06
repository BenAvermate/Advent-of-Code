"""Solution template; each part receives the complete input as a string."""

from typing import TypeAlias
from util.parser import parse_by_line
import networkx as nx


Answer: TypeAlias = int | str

########################
######## Part 1 ########
########################
def part1(input_data: str) -> Answer:
    nodes = {node: adj_nodes.split(",") for line in parse_by_line(input_data) for node, adj_nodes in [line.split("-")]}

    graph = nx.Graph()
    for node, adj_nodes in nodes.items():
        for adj_node in adj_nodes:
            graph.add_edge(node, adj_node)

    return nx.center(graph)

########################
######## Part 2 ########
########################
def part2(input_data: str) -> Answer:
    raise NotImplementedError
