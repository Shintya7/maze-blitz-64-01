"""64-Maze Blitz: fastest Python solver.

Reads the batch from /input/<id>.in (the only file in /input) and writes
one answer per maze to /output/<id>.out. Falls back to stdin/stdout only
when /input holds no .in file (the listing's sample check); in grading,
stdin is closed and stdout is not read, so file mode is what counts.

Each maze: fewest steps from 'S' to 'E' (4-directional, '#' walls), or -1.
Method: bidirectional breadth-first search over a flat grid padded with
walls, one integer index per cell, no per-cell tuples, dicts or sets.
Distances are sign-encoded in a single int list: >0 means visited from
'S' (stored depth + 1), <0 means visited from 'E' (stored -(depth + 1)),
0 means unvisited. Each neighbour therefore costs one grid test and one
distance test. Both frontiers expand one level per round, so their depths
stay balanced. The first round that finds any meeting yields the shortest
distance: no meeting can occur before round ceil(L/2), and the midpoint
of a shortest path meets in that round, so the minimum candidate over
the round is exactly L. If either frontier empties with no meeting,
there is no path (-1): a path would force the exhausted side to have
generated 'E' (or 'S'), which is visited by the other side.
"""
import os
import sys

WALL = 35  # ord('#')
INF = 1 << 30


def solve_maze(grid, w, start, goal, n):
    """Shortest steps S->E by bidirectional BFS, or -1 if unreachable."""
    dist = [0] * n
    dist[start] = 1
    dist[goal] = -1
    fa = [start]
    fb = [goal]
    g = grid
    d = dist
    wl = WALL
    da = 0
    db = 0
    while True:
        # One level out from S: new cells sit at depth da + 1 (stored da + 2).
        # A neighbour visited from E (stored -(e + 1)) meets at da + 1 + e.
        na = []
        app = na.append
        best = INF
        nd = da + 2
        for u in fa:
            v = u - 1
            if g[v] != wl:
                dv = d[v]
                if dv == 0:
                    d[v] = nd
                    app(v)
                elif dv < 0 and da - dv < best:
                    best = da - dv
            v = u + 1
            if g[v] != wl:
                dv = d[v]
                if dv == 0:
                    d[v] = nd
                    app(v)
                elif dv < 0 and da - dv < best:
                    best = da - dv
            v = u - w
            if g[v] != wl:
                dv = d[v]
                if dv == 0:
                    d[v] = nd
                    app(v)
                elif dv < 0 and da - dv < best:
                    best = da - dv
            v = u + w
            if g[v] != wl:
                dv = d[v]
                if dv == 0:
                    d[v] = nd
                    app(v)
                elif dv < 0 and da - dv < best:
                    best = da - dv
        # Any meeting found while expanding from S is the shortest path:
        # in the first meeting round its candidate equals L exactly.
        if best < INF:
            return best
        if not na:
            return -1
        fa = na
        da += 1
        # One level out from E: new cells sit at depth db + 1 (stored
        # -(db + 2)). A neighbour visited from S (stored a + 1) meets at
        # db + 1 + a. Take the minimum over the whole level: a meeting in
        # this round can read L + 1 before the midpoint meeting (L) is
        # generated, so the first candidate found here is not enough.
        nb = []
        app = nb.append
        best = INF
        nd = -(db + 2)
        for u in fb:
            v = u - 1
            if g[v] != wl:
                dv = d[v]
                if dv == 0:
                    d[v] = nd
                    app(v)
                elif dv > 0 and db + dv < best:
                    best = db + dv
            v = u + 1
            if g[v] != wl:
                dv = d[v]
                if dv == 0:
                    d[v] = nd
                    app(v)
                elif dv > 0 and db + dv < best:
                    best = db + dv
            v = u - w
            if g[v] != wl:
                dv = d[v]
                if dv == 0:
                    d[v] = nd
                    app(v)
                elif dv > 0 and db + dv < best:
                    best = db + dv
            v = u + w
            if g[v] != wl:
                dv = d[v]
                if dv == 0:
                    d[v] = nd
                    app(v)
                elif dv > 0 and db + dv < best:
                    best = db + dv
        if best < INF:
            return best
        if not nb:
            return -1
        fb = nb
        db += 1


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
        out.append(str(solve_maze(grid, w, start, goal, n)))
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
