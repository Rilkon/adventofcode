import math
import pathlib
import sys
from copy import deepcopy
from collections import Counter


def parse(parsedata):
    return [ids for ids in parsedata.splitlines()]

def part1(data):
    return math.prod([int(n[0]) for n in Counter(data).most_common(3)])

def part2(data):
    return math.prod([int(n[0]) for n in Counter(data).most_common()[:-4:-1]])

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