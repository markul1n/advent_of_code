from collections import Counter
from functools import cache
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))

from aoc import *

COLOURS = "roygbv"

distances = {}

for a in COLOURS:
    for b in COLOURS:
        posA = COLOURS.index(a)
        posB = COLOURS.index(b)
        if posB <= posA:
            posB += len(COLOURS)
        distances[(a,b)] = posB - posA
        
def part1():
    distance = 0
    curr = COLOURS[0]
    commands = read_line()
    for c in commands:
        distance+=distances[(curr,c)]
        curr = c
    print(distance)

def part2():
    counter = Counter()
    commands = read_line()
    for c in commands:
        counter[c] += 1

    curr = COLOURS[0]
    total = 0
    for _ in range(len(commands)):
        best = -1

        for nxt,f in counter.items():
            if f > 0:
                if best == -1:
                    best = nxt
                else:
                    if distances[(curr,nxt)] > distances[(curr,best)]:
                        best = nxt
        counter[best]-=1
        total += distances[(curr,best)]
        curr = best

    print(total)

part1()
part2()

