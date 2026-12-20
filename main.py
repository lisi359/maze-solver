# Fastest Python maze shortest-path solver.
#
# One test file holds several mazes separated by a blank line. Each
# maze is copied into a wall-padded grid, so the four neighbours of a
# cell are fixed offsets with no edge checks and no row wrap-around.
# Breadth-first search over a flat queue with a bytearray of visited
# marks finds the shortest S-to-E distance; the search stops the
# moment E is first reached, which breadth-first order guarantees is
# along a shortest path. Unreachable exits answer -1.
import os
import sys
from array import array

WALL = 35  # '#'


def solve_maze(rows):
    height = len(rows)
    width = len(rows[0])
    stride = width + 2
    grid = bytearray(b"#" * (stride * (height + 2)))
    for r, row in enumerate(rows):
        start = (r + 1) * stride + 1
        grid[start:start + width] = row
    start = grid.index(83)  # 'S'
    goal = grid.index(69)  # 'E'
    visited = bytearray(len(grid))
    visited[start] = 1
    queue = array("i", [start])
    depth = array("i", [0])
    head = 0
    append_cell = queue.append
    append_depth = depth.append
    while head < len(queue):
        cell = queue[head]
        dist = depth[head] + 1
        head += 1
        for nxt in (cell - stride, cell + stride, cell - 1, cell + 1):
            if grid[nxt] != WALL and not visited[nxt]:
                if nxt == goal:
                    return dist
                visited[nxt] = 1
                append_cell(nxt)
                append_depth(dist)
    return -1


def solve_file(data):
    answers = []
    for block in data.strip(b"\n").split(b"\n\n"):
        if block:
            answers.append(str(solve_maze(block.split(b"\n"))))
    return "\n".join(answers) + "\n"


def main():
    inputs = []
    if os.path.isdir("/input"):
        inputs = sorted(os.listdir("/input"))
    if inputs:
        name = inputs[0]
        with open(os.path.join("/input", name), "rb") as handle:
            data = handle.read()
        answer = solve_file(data)
        os.makedirs("/output", exist_ok=True)
        stem = name[:-3] if name.endswith(".in") else name
        with open(os.path.join("/output", stem + ".out"), "w") as handle:
            handle.write(answer)
    else:  # local check by hand
        sys.stdout.write(solve_file(sys.stdin.buffer.read()))


if __name__ == "__main__":
    main()
