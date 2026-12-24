import os, sys
from collections import deque


def solve_case(rows, h, w):
    start = goal = None
    for y, row in enumerate(rows):
        s = row.find('S')
        if s != -1:
            start = (y, s)
        g = row.find('G')
        if g != -1:
            goal = (y, g)
    if start is None or goal is None:
        return -1
    if start == goal:
        return 0
    # BFS with a flat distance list (-1 = unvisited); early exit on the goal.
    dist = [-1] * (h * w)
    q = deque()
    sy, sx = start
    q.append((sy, sx))
    dist[sy * w + sx] = 0
    gy, gx = goal
    while q:
        y, x = q.popleft()
        d = dist[y * w + x] + 1
        for ny, nx in ((y - 1, x), (y + 1, x), (y, x - 1), (y, x + 1)):
            if 0 <= ny < h and 0 <= nx < w:
                idx = ny * w + nx
                if dist[idx] == -1 and rows[ny][nx] != '#':
                    if ny == gy and nx == gx:
                        return d
                    dist[idx] = d
                    q.append((ny, nx))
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
        rows = [lines[pos + i].decode('latin-1') for i in range(h)]
        pos += h
        out.append(str(solve_case(rows, h, w)))
    os.makedirs(out_dir, exist_ok=True)
    open(os.path.join(out_dir, name[:-3] + ".out"), "w").write('\n'.join(out) + ('\n' if out else ''))


if __name__ == '__main__':
    main()
