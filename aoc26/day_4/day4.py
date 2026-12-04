import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))
from aoc import *

def getMin(line):
    N = len(line)
    for L in range(1, N):
        good = True
        for i in range(L):
            if not good:
                break
            j = i
            prev = None
            while good and j < N:
                if line[j] != "?":
                    if prev is None:
                        prev = line[j]
                    elif prev != line[j]:
                        good = False
                j += L
        if good:
            return L
    return N


def part1():
    lines = read_lines()
    count = 0
    for line in lines:
        count += getMin(line)

    print(count)


def part2():
    code = "".join(read_lines())
    length = getMin(code)
    print(length)


part1()
part2()
