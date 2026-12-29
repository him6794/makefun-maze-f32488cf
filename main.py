import os, sys
from collections import deque


def solve_case(rows, h, w):
    # rows are bytes; find S/G by bytes search.
    start = goal = None
    for y, row in enumerate(rows):
        s = row.find(b"S")
        if s != -1: start = (y, s)
        g = row.find(b"G")
        if g != -1: goal = (y, g)
    if start is None or goal is None: return -1
    if start == goal: return 0
    # Padded flat grid: border cells are walls (byte 35), so neighbour
    # expansion needs no bounds checks. Bidirectional BFS, smaller
    # frontier expanded one level at a time.
    W = w + 2
    grid = bytearray(b"#" * (W * (h + 2)))
    for y in range(h):
        grid[(y + 1) * W + 1:(y + 1) * W + 1 + w] = rows[y]
    start = (start[0] + 1) * W + (start[1] + 1)
    goal = (goal[0] + 1) * W + (goal[1] + 1)
    distA = [-1] * (W * (h + 2)); distB = [-1] * (W * (h + 2))
    distA[start] = 0; distB[goal] = 0
    frontA = [start]; frontB = [goal]
    dA = dB = 0
    while frontA and frontB:
        if len(frontA) <= len(frontB):
            nxt = []
            for idx in frontA:
                nd = dA + 1
                n = idx - W
                if distA[n] == -1 and grid[n] != 35:
                    if distB[n] != -1: return nd + distB[n]
                    distA[n] = nd; nxt.append(n)
                n = idx + W
                if distA[n] == -1 and grid[n] != 35:
                    if distB[n] != -1: return nd + distB[n]
                    distA[n] = nd; nxt.append(n)
                n = idx - 1
                if distA[n] == -1 and grid[n] != 35:
                    if distB[n] != -1: return nd + distB[n]
                    distA[n] = nd; nxt.append(n)
                n = idx + 1
                if distA[n] == -1 and grid[n] != 35:
                    if distB[n] != -1: return nd + distB[n]
                    distA[n] = nd; nxt.append(n)
            frontA = nxt; dA += 1
        else:
            nxt = []
            for idx in frontB:
                nd = dB + 1
                n = idx - W
                if distB[n] == -1 and grid[n] != 35:
                    if distA[n] != -1: return nd + distA[n]
                    distB[n] = nd; nxt.append(n)
                n = idx + W
                if distB[n] == -1 and grid[n] != 35:
                    if distA[n] != -1: return nd + distA[n]
                    distB[n] = nd; nxt.append(n)
                n = idx - 1
                if distB[n] == -1 and grid[n] != 35:
                    if distA[n] != -1: return nd + distA[n]
                    distB[n] = nd; nxt.append(n)
                n = idx + 1
                if distB[n] == -1 and grid[n] != 35:
                    if distA[n] != -1: return nd + distA[n]
                    distB[n] = nd; nxt.append(n)
            frontB = nxt; dB += 1
    return -1


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    name = next((fn for fn in sorted(os.listdir(in_dir)) if fn.endswith(".in")), None)
    if name is None: return
    lines = open(os.path.join(in_dir, name), "rb").read().splitlines()
    if not lines:
        return
    t = int(lines[0])
    pos = 1
    out = []
    for _ in range(t):
        if pos >= len(lines):
            break
        parts = lines[pos].split()
        pos += 1
        if len(parts) < 2:
            out.append('-1')
            continue
        h, w = int(parts[0]), int(parts[1])
        rows = list(lines[pos:pos + h])
        pos += h
        out.append(str(solve_case(rows, h, w)))
    os.makedirs(out_dir, exist_ok=True)
    open(os.path.join(out_dir, name[:-3] + ".out"), "w").write('\n'.join(out) + ('\n' if out else ''))


if __name__ == '__main__':
    main()
