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
    password_seed = string_step(seed, pass_stop)
    return password_seed[pass_start-1:pass_stop-1]

def calculate_password(password_seed: str, pass_start: int, pass_length: str) -> str:
    seed_length = len(password_seed)

    def calculate_character(position: int) -> str:
        """Resolve one generated character position.

        The password grows by appending a reversed string of length ``step``.

        To resolve a position:
        1. Find the step whose newly appended string contains the position.
        2. Convert the position to its offset within that string.
        3. Convert that offset to the earlier character copied in reverse.
        4. Repeat until the position is in the original seed.
        """
        while position >= seed_length:
            # The length after step n is seed_length + 1 + ... + n.
            low = 1
            high = 2
            # Grow high until the password is long enough to contain
            # position. This gives binary search a guaranteed upper bound.
            while seed_length + high * (high + 1) // 2 <= position:
                high *= 2

            # Binary search for the first step whose completed length
            # extends beyond the requested position.
            while low < high:
                # Check the middle step and discard the half that cannot contain the requested position.
                step = (low + high) // 2
                if seed_length + step * (step + 1) // 2 <= position:
                    low = step + 1
                else:
                    high = step

            step = low
            # Find the first index of the block appended during this step.
            previous_length = seed_length + (step - 1) * step // 2
            offset = position - previous_length

            # The block is reversed, so its offset maps from the block's
            # end back to the character copied from the previous password:
            # the first appended character comes from index 2 * step - 2.
            position = (2 * step - 2) - offset

        return password_seed[position]

    return "".join(
        calculate_character(pass_start - 1 + char_pos)
        for char_pos in range(int(pass_length))
    )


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
    seed, pass_start, pass_length = [line.split(": ")[1] for line in parse_by_line(input_data)]
    return calculate_password(seed, int(pass_start)+100000000000000, int(pass_length))
