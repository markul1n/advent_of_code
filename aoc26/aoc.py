import re
import sys
from pathlib import Path


INPUT_FILE = "input.txt"
EXAMPLE = "example.txt"

INF = 10 ** 20

def read_lines(filename: str = INPUT_FILE) -> list[str]:
    """Read all lines, trim each, strip trailing empty lines."""
    lines = Path(filename).read_text().splitlines()
    lines = [line.strip() for line in lines]
    while lines and not lines[-1]:
        lines.pop()
    return lines



def parse_nums(line: str, sep: str | None = None) -> list[int]:
    """Extract integers, or split by a literal separator when provided."""
    if sep is None:
        return [int(x) for x in re.findall(r"-?\d+", line)]

    return [int(part.strip()) for part in line.split(sep) if part.strip()]



def read_line(filename: str = INPUT_FILE) -> str:
    lines = read_lines(filename)
    if not lines:
        print(f"Input file is empty: {filename}", file=sys.stderr)
        sys.exit(1)
    return lines[0]


def read_blocks(filename: str = INPUT_FILE) -> list[list[str]]:
    """Split input into blocks separated by blank lines."""
    blocks = []
    current = []
    for line in read_lines(filename):
        if not line:
            if current:
                blocks.append(current)
                current = []
        else:
            current.append(line)
    if current:
        blocks.append(current)
    return blocks


def read_grid_separated(filename: str = INPUT_FILE) -> list[list[str]]:
    """Read first block as a grid of whitespace-separated tokens."""
    blocks = read_blocks(filename)
    lines = blocks[0]
    return [line.split() for line in lines]


def read_grid(filename: str = INPUT_FILE) -> list[list[str]]:
    """Read first block as a grid where each char is a cell."""
    blocks = read_blocks(filename)
    return [list(line) for line in blocks[0]]

