from collections import Counter
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))

from aoc import *

def get(rev = True):
    nums = read_lines()
    counter = Counter()
    for num in nums:
        counter[int(num)]+=1

    sortedCounts = []

    for num,freq in counter.items():
        sortedCounts.append((freq,num))
        sortedCounts.sort(reverse=rev)
        if(len(sortedCounts))>3:
            sortedCounts.pop()

    return sortedCounts[0][1] *sortedCounts[1][1] *sortedCounts[2][1] 

def part1():
    print(get())

def part2():
    print(get(False))

part1()
part2()

