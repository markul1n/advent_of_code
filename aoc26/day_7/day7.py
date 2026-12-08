
from z3 import Real, RealVal, Solver, Or, sat, unsat
import re
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).parent.parent))

from aoc import *



def solve_linear_system(A, C):
    """Solve A * X = C and return one exact solution.
    """

    if not A or not A[0]:
        raise ValueError("A must be a non-empty matrix")

    row_count = len(A)
    column_count = len(A[0])

    if any(len(row) != column_count for row in A):
        raise ValueError("A is not rectangular")

    if len(C) != row_count:
        raise ValueError("C must contain one value for each row of A")

    def number(value):
        return RealVal(str(value))

    X = [Real(f"x{i}") for i in range(column_count)]
    solver = Solver()

    for row, expected in zip(A, C):
        solver.add(
            sum(
                number(coefficient) * variable
                for coefficient, variable in zip(row, X)
            )
            == number(expected)
        )

    if solver.check() != sat:
        raise ValueError("The system has no solution")

    model = solver.model()

    solution = [
        model.eval(variable, model_completion=True)
        for variable in X
    ]

    return solution


def part1():
    lines = read_lines()

    equations = []
    indices = {}
    index = 0

    def addIndex(var):
        nonlocal index

        if var not in indices:
            indices[var] = index
            index += 1

    for line in lines:
        if "is at" in line:
            node, coord = line.split("is at")
            node = node.strip()
            x, y = parse_nums(coord, sep=",")
            addIndex(node)
            equations.append(("EXACT", node, x, y))
        elif "from" in line:
            u, coord, v = re.split(r"\bis\b|\bfrom\b", line)
            dx, dy = parse_nums(coord, sep=",")
            u = u.strip()
            v = v.strip()
            addIndex(u)
            addIndex(v)
            equations.append(("FROM", u, v, dx, dy))
        else:
            mid, a, b = re.split(
                r"\bis between\b|\band\b",
                line,
            )
            mid = mid.strip()
            a = a.strip()
            b = b.strip()
            addIndex(a)
            addIndex(b)
            addIndex(mid)
            equations.append(("BETWEEN", mid, a, b))

    N = len(equations)
    W = len(indices)

    XA = [[0 for _ in range(W)] for _ in range(N)]
    XC = [0 for _ in range(N)]

    YA = [[0 for _ in range(W)] for _ in range(N)]
    YC = [0 for _ in range(N)]

    for i, eq in enumerate(equations):
        if eq[0] == "EXACT":
            _, node, x, y = eq
            varIndex = indices[node]
            XA[i][varIndex] = 1
            XC[i] = x
            YA[i][varIndex] = 1
            YC[i] = y
        elif eq[0] == "FROM":
            _, u, v, dx, dy = eq
            varIndex1 = indices[u]
            varIndex2 = indices[v]
            XA[i][varIndex1] += 1
            XA[i][varIndex2] -= 1
            XC[i] = dx
            YA[i][varIndex1] += 1
            YA[i][varIndex2] -= 1
            YC[i] = dy
        else:
            _, mid, a, b = eq
            varIndex1 = indices[mid]
            varIndex2 = indices[a]
            varIndex3 = indices[b]
            XA[i][varIndex1] += 2
            XA[i][varIndex2] -= 1
            XA[i][varIndex3] -= 1
            XC[i] = 0
            YA[i][varIndex1] += 2
            YA[i][varIndex2] -= 1
            YA[i][varIndex3] -= 1
            YC[i] = 0


    xes = solve_linear_system(XA, XC)
    ys = solve_linear_system(YA, YC)

    shovelIndex = indices["SHOVEL"]
    xIndex = indices["X"]

    print("SHOVEL:", xes[shovelIndex], ys[shovelIndex])
    print("X:", xes[xIndex], ys[xIndex])

part1()
