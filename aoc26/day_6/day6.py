import sys
from pathlib import Path
from collections import defaultdict
sys.path.insert(0, str(Path(__file__).parent.parent))
import math
from aoc import *

def readGraph(file = INPUT_FILE):
    lines = read_lines(file)
    graph = defaultdict(set)
    for line in lines:
        node,connected = line.split("-")
        node = int(node)
        for c in connected.split(","):
            graph[node].add(int(c))
            graph[int(c)].add(node)
    return graph


def getDistances(gr):
    N = max(gr.keys())+1
    distance = [[0 if i == j else INF for i in range(N)] for j in range(N)]
    for node,children in gr.items():
        for c in children:
            distance[node][c] = 1
            distance[c][node] = 1
    for k in range (N):
        for i in range (N):
            for j in range (N):
                if distance[i][k] != INF and distance[k][j] != INF:
                    distance[i][j] = min(distance[i][j], distance[i][k] + distance[k][j])
    return distance

gr = readGraph()
distance = getDistances(gr)

def part1():
    corners = []
    for node,children in gr.items():
        if len(children) == 2:
            corners.append(node)

    assert len(corners) == 4

    res = []
    distance = getDistances(gr)
    for node in gr.keys():
        dist = set()
        for c in corners:
            dist.add(distance[c][node])
        if len(dist) == 1:
            res.append(node)
        
    assert len(res) == 1

    print(res[0])


def part2():
    # ID 1 goes at coordinates 47,30.
    # ID 2 goes at coordinates 29,59.
    # ID 3 goes at coordinates 56,35. 
    # what are the coordinates of the light with ID 2026?
    GIVEN_NODE = 2026
    corners = []
    for node,children in gr.items():
        if len(children) == 2:
            corners.append(node)

    assert len(corners) == 4

    N = len(gr.keys())
    width = int(math.sqrt(N))

    for i in range(4):
        for j in range(4):
            if i == j :
                continue
            coordinates = {}
            seen = set()
            start = corners[i]
            target = corners[j]
            if distance[start][target] != width-1:
                continue
            curr = start
            x = 0
            while len(seen) < len(gr):
                y = 0
                seen.add(curr)
                coordinates[curr] = (x,y)
                while target not in seen:
                    best = start
                    for nxt in gr[curr]:
                        if distance[nxt][target] < distance[best][target]:
                            best = nxt
                    curr = best
                    seen.add(curr)
                    coordinates[curr] = (x,y)
                    y+=1

                #go to the next row
                #new target
                for nxt in gr[target]:
                    if nxt not in seen:
                        target = nxt
                #new start
                for nxt in gr[start]:
                    if nxt not in seen:
                        start = nxt
                        curr = start
                x+=1


            points = [[1,47,30],[2,29,59],[3,56,35]]

            dx_set = set()
            dy_set = set()
            for i,x,y in points:
                dx_set.add(x - coordinates[i][0])
                dy_set.add(y - coordinates[i][1])
            if(len(dx_set) == 1 and len(dy_set)==1):
                dx = dx_set.pop()
                dy = dy_set.pop()
                print(coordinates[GIVEN_NODE][0] + dx,coordinates[GIVEN_NODE][1]+dy)
                return
    raise Exception("Not Found!")


part1()
part2()

