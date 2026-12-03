import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))

from aoc import *

TREE = "#"

def part1():
    grid = read_grid()
    R = len(grid)
    C = len(grid[0])
    count = 0
    for x in range(R):
        for y in range(C):
            if grid[x][y] == TREE:
                mx_sz = min(R-x-1,C-y-1)
                for sz in range(1,mx_sz+1):
                    if grid[x+sz][y] ==  grid[x][y+sz] == grid[x+sz][y+sz] == TREE:
                        count+=1
    print(count)

def part2():
    grid = read_grid()
    R = len(grid)
    C = len(grid[0])
    count = 0

    def get(x,y):
        if 0 <= x < R and 0 <= y < C:
            return grid[x][y]
        return None
    
    for x in range(R):
        for y in range(C):
            if grid[x][y] == TREE:
                mx = min(R-1,C-1)
                for sz in range(1,mx+1):
                    for rot in range(mx+1):        
                            if TREE == get(x+rot,y+sz) == get(x+rot+sz,y-rot+sz) == get(x+sz,y-rot):
                                count+=1



    print(count)

part1()
part2()

