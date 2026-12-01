"""Solution template for one Advent of Code day."""

from typing import TypeAlias
from util.parser import parse_by_line
from math import prod
from collections import Counter


Answer: TypeAlias = int | str

########################
######## Part 1 ########
########################
def part1(input_data: str) -> Answer:
    # result = {}
    # for nr in map(int, parse_by_line(input_data)):
    #     if nr in result.keys():
    #         result[nr] = result[nr] + 1
    #     else:
    #         result[nr] = 0
    # result = sorted(result.items(),key=lambda item: item[1],reverse=True)
    # return result[0][0] * result[1][0] * result[2][0]

    counts = Counter(map(int, parse_by_line(input_data)))
    return prod(number for number, _ in counts.most_common(3))


########################
######## Part 2 ########
########################
def part2(input_data: str) -> Answer:
    # result = {}
    # for nr in map(int,parse_by_line(input_data)):
    #     if nr in result.keys():
    #         result[nr] = result[nr] + 1
    #     else:
    #         result[nr] = 0
    # result = sorted(result.items(),key=lambda item: item[1])
    # return result[0][0] * result[1][0] * result[2][0]

    counts = Counter(map(int, parse_by_line(input_data)))
    return prod(number for number, _ in counts.most_common()[-3:])
