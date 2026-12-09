"""64-Maze Blitz: fastest Python solver.

Reads the batch from /input/<id>.in (the only file in /input) and writes
one answer per maze to /output/<id>.out. Falls back to stdin/stdout only
when /input holds no .in file (the listing's sample check); in grading,
stdin is closed and stdout is not read, so file mode is what counts.

Each maze: fewest steps from 'S' to 'E' (4-directional, '#' walls), or -1.
Method: breadth-first search over a flat grid padded with walls, one
integer index per cell, no per-cell tuples or dicts — the reference shape
the rules describe (0.09-0.21s per hidden test). Builder: replace with a
faster search (e.g. bidirectional BFS) if it stays correct on every edge
case in RULES.txt and beats this on the practice test.
"""
import os
import sys
from collections import deque

WALL = 35  # ord('#')


def bfs(grid, w, start, goal, n):
    """Shortest steps from start to goal on the padded flat grid, or -1."""
    dist = [-1] * n
    dist[start] = 0
    q = deque([start])
    while q:
        u = q.popleft()
        du = dist[u] + 1
        # Neighbours: left, right, up, down. Padding is '#', so no bounds
        # check is needed and no step can wrap to another row.
        for v in (u - 1, u + 1, u - w, u + w):
            if grid[v] != WALL and dist[v] < 0:
                if v == goal:
                    return du
                dist[v] = du
                q.append(v)
    return -1


def solve(data):
    toks = data.split()
    it = iter(toks)
    t = int(next(it))
    out = []
    for _ in range(t):
        r = int(next(it))
        c = int(next(it))
        w = c + 2
        n = (r + 2) * w
        grid = bytearray(b"#" * n)
        start = goal = -1
        for row in range(r):
            line = next(it)
            base = (row + 1) * w + 1
            grid[base:base + c] = line
            s = line.find(b"S")
            if s >= 0:
                start = base + s
            e = line.find(b"E")
            if e >= 0:
                goal = base + e
        out.append(str(bfs(grid, w, start, goal, n)))
    return ("\n".join(out) + "\n").encode()


def main():
    in_dir = "/input"
    names = []
    try:
        names = [f for f in os.listdir(in_dir) if f.endswith(".in")]
    except OSError:
        names = []
    if names:
        name = names[0]
        with open(os.path.join(in_dir, name), "rb") as f:
            data = f.read()
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/" + name[:-3] + ".out"
        with open(out_path, "wb") as f:
            f.write(solve(data))
    else:
        sys.stdout.buffer.write(solve(sys.stdin.buffer.read()))


if __name__ == "__main__":
    main()
