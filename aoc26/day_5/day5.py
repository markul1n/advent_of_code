import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))
from collections import deque
from collections import defaultdict
from aoc import *

def parseCommands(line):
    commands = line.split()
    command_functions = []
    for c in commands:
        command = c[1:-1]
        func = None
        if(len(command) == 1):
            func = lambda curr ,cmd=command: curr * 10 + int(cmd[0])
        elif len(command) == 2 and command[0] == "*":
            func = lambda curr ,cmd=command: curr * int(cmd[1])
        elif len(command) == 2 and command[0] == "/":
            func = lambda curr ,cmd=command: curr // int(cmd[1])
        elif command == "oct":
            func = lambda curr: int(str(oct(curr))[2:])
        elif command == "bksp":
            func = lambda curr : curr // 10
        elif len(command) == 4 and command[1:3] == "->":
            func = lambda curr,cmd=command : int(str(curr).replace(cmd[0],cmd[3]))
        else:
            raise Exception("Unexpected command!",command)
  
        command_functions.append(func)
    return command_functions

def part1():
    commands = parseCommands(read_line())
    MX_STEPS = 3
    minSteps = defaultdict(lambda : INF)
    total = 0
    seen = set()
    q = deque([(0,0)])
    while q:
        num,steps = q.popleft()
        for command in commands:
            new_val = command(num)
            if steps+1 <= MX_STEPS and minSteps[new_val] > steps+1:
                minSteps[new_val] = steps+1
                if new_val not in seen:
                    total+= new_val
                seen.add(new_val)
                q.append((new_val,steps+1))
    print(total)


def part2():
    commands = parseCommands(read_line())
    MX = 9999
    total = 0
    seen = set()
    q = deque([0])
    while q:
        num = q.popleft()
        for command in commands:
            new_val = command(num)
            if new_val <= MX and new_val not in seen:
                total+= new_val
                seen.add(new_val)
                q.append(new_val)
    print(total)

part1()
part2()

