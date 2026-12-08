"""Solution template; each part receives the complete input as a string."""

from typing import TypeAlias
from util.parser import parse_by_line


Answer: TypeAlias = int | str


def string_step(password: str, min_stop_length: int, step: int = 1) -> str:
    if len(password) >= min_stop_length:
        return password

    # find the N letters
    # starting from Nth letter
    substring = password[step-1:2*step-1]
    # copy in reverse
    # append at end
    return string_step(password + substring[::-1], min_stop_length, step+1)



def find_password(seed: str, pass_start: int, pass_length: str) -> str:
    pass_stop= pass_start+pass_length
    seed_string = string_step(seed, pass_stop)
    return seed_string[pass_start-1:pass_stop-1]


########################
######## Part 1 ########
########################
def part1(input_data: str) -> Answer:
    seed, pass_start, pass_length = [line.split(": ")[1] for line in parse_by_line(input_data)]
    return find_password(seed, int(pass_start), int(pass_length))

########################
######## Part 2 ########
########################
def part2(input_data: str) -> Answer:
    raise NotImplementedError
