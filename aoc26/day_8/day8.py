import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))

from aoc import *
import math

def parse():
    lines = read_lines()
    seed = lines[0].split(":")[1].strip()
    start = int(lines[1].split(":")[1])-1
    length = int(lines[2].split(":")[1])
    return seed,start,length

def part1():
    seed,start,length = parse()
    curr = seed
    step = 1
    while len(curr) < start+length:
        pos = step-1
        curr+= curr[pos:step-1+step][::-1]
        step+=1
    print(curr[start:start+length])


def part2():
    OFFSET = 100000000000000
    seed,start,length = parse()
    start+= OFFSET
    step = 1
    L = len(seed)
    step = 1
    while L < start+length:
        L+=step
        step+=1
    
    def go(currL, index):
        while index >= len(seed):
            added = currL - len(seed)
            # L = L0 + 1 + 2 + 3 + 4...
            copied = (-1 + math.isqrt(1 + 8*added)) // 2
            prevL = currL - copied
            if index >= prevL:
                copiedIndex = index - prevL
                index = 2*copied - 2 - copiedIndex
            currL = prevL
        return seed[index]

        

    res = ""

    for i in range(length):
        res+= go(L,start+i)

    print(res)



part1()
part2()

