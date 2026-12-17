"""Fastest maze shortest-path solver.

Bidirectional, level-synchronous BFS that always expands the smaller
frontier, over a wall-padded bytearray grid.  Visited cells are marked
in place (1 = reached from S, 2 = reached from E), so the inner loop
needs no distance array, no queue object and no bounds checks: the
padding ring of walls stops every move at the grid edge.
"""

import os
import sys


def solve(maze):
    lines = maze.split(b"\n")
    if not lines[-1]:
        lines.pop()
    cols = len(lines[0])
    rows = len(lines)
    width = cols + 2
    grid = bytearray(b"#" * (width * (rows + 2)))
    offset = width + 1
    for line in lines:
        grid[offset:offset + cols] = line
        offset += width

    stride = cols + 1
    pos = maze.find(b"S")
    start = (pos // stride + 1) * width + pos % stride + 1
    pos = maze.find(b"E")
    exit_ = (pos // stride + 1) * width + pos % stride + 1
    grid[start] = 1
    grid[exit_] = 2

    front_a = [start]
    front_b = [exit_]
    depth_a = 0
    depth_b = 0
    mark_a = 1
    mark_b = 2
    g = grid
    w = width

    while front_a and front_b:
        if len(front_b) < len(front_a):
            front_a, front_b = front_b, front_a
            depth_a, depth_b = depth_b, depth_a
            mark_a, mark_b = mark_b, mark_a
        nxt = []
        append = nxt.append
        mark = mark_a
        other = mark_b
        for cell in front_a:
            n = cell - w
            v = g[n]
            if v == 46:  # '.'
                g[n] = mark
                append(n)
            elif v == other:
                return depth_a + depth_b + 1
            n = cell + w
            v = g[n]
            if v == 46:
                g[n] = mark
                append(n)
            elif v == other:
                return depth_a + depth_b + 1
            n = cell - 1
            v = g[n]
            if v == 46:
                g[n] = mark
                append(n)
            elif v == other:
                return depth_a + depth_b + 1
            n = cell + 1
            v = g[n]
            if v == 46:
                g[n] = mark
                append(n)
            elif v == other:
                return depth_a + depth_b + 1
        front_a = nxt
        depth_a += 1
    return -1


def main():
    try:
        names = os.listdir("/input")
    except OSError:
        names = None
    if names:
        name = names[0]
        with open("/input/" + name, "rb") as fh:
            data = fh.read()
        out_path = "/output/" + name.rsplit(".", 1)[0] + ".out"
    else:
        data = sys.stdin.buffer.read()
        out_path = None
    answers = [str(solve(maze)) for maze in data.split(b"\n\n") if maze]
    text = "\n".join(answers) + "\n"
    if out_path is None:
        sys.stdout.write(text)
    else:
        with open(out_path, "w") as fh:
            fh.write(text)


if __name__ == "__main__":
    main()
