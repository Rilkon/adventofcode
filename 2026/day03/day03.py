import math
import pathlib
import sys
from copy import deepcopy
from collections import Counter


def parse(parsedata):

    trees = set()
    for y, line in enumerate(parsedata.splitlines()):
        for x, value in enumerate(line):
            if value == "#":
                trees.add((x,y))
    return trees


def part1and2(trees):
    p1count = 0
    p2count = 0


    for tree in trees:
        for bl in trees:
            dx = bl[0] - tree[0]
            dy = bl[1] - tree[1]

            if dy <= 0:
                continue

            # p1: Square with horizontal/vertical alignment
            if dx == 0:
                ur_corner = (tree[0] + dy, tree[1])
                lr_corner = (bl[0] + dy, bl[1])

                if ur_corner in trees and lr_corner in trees:
                    p1count += 1
                    p2count += 1

            # p2: Square with 90° rotation possible
            elif dx < 0:
                ur_corner = (tree[0] + dy, tree[1] - dx)
                lr_corner = (bl[0] + dy, bl[1] - dx)

                if ur_corner in trees and lr_corner in trees:
                    p2count += 1

    return p1count, p2count



def solve(puzzle_data):
    data = parse(puzzle_data)
    solution1, solution2 = part1and2(deepcopy(data))
    return solution1, solution2


if __name__ == "__main__":
    for path in sys.argv[1:]:
        print(f"{path}:")
        puzzle_input = pathlib.Path(path).read_text().strip()
        solutions = solve(puzzle_input)
        print("\n".join(str(solution) for solution in solutions))
