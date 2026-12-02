import math
import pathlib
import sys
from copy import deepcopy
from collections import Counter


def parse(parsedata):
    distances = {
        "r": {"r": 6, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5},
        "o": {"r": 5, "o": 6, "y": 1, "g": 2, "b": 3, "v": 4},
        "y": {"r": 4, "o": 5, "y": 6, "g": 1, "b": 2, "v": 3},
        "g": {"r": 3, "o": 4, "y": 5, "g": 6, "b": 1, "v": 2},
        "b": {"r": 2, "o": 3, "y": 4, "g": 5, "b": 6, "v": 1},
        "v": {"r": 1, "o": 2, "y": 3, "g": 4, "b": 5, "v": 6},
    }
    instructions = "".join(parsedata.splitlines())
    return instructions, distances


def part1(data):
    instructions, distances = data
    distance = 0
    currpos = "r"
    for letter in instructions:
        distance = distance + distances[currpos][letter]
        currpos = letter

    return distance


def part2(data):
    instructions, distances = data

    remaining = Counter(instructions)
    distance = 0
    currpos = "r"

    while remaining:
        letter = max(remaining, key=lambda l: distances[currpos][l])
        distance += distances[currpos][letter]
        currpos = letter

        remaining[letter] -= 1
        if remaining[letter] == 0:
            del remaining[letter]

    return distance


def solve(puzzle_data):
    data = parse(puzzle_data)
    solution1 = part1(deepcopy(data))
    solution2 = part2(data)
    return solution1, solution2


if __name__ == "__main__":
    for path in sys.argv[1:]:
        print(f"{path}:")
        puzzle_input = pathlib.Path(path).read_text().strip()
        solutions = solve(puzzle_input)
        print("\n".join(str(solution) for solution in solutions))
