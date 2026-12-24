import os, sys
from collections import deque


def solve_case(rows, h, w):
    # rows are bytes; find S/G by bytes search.
    start = goal = -1
    for y, row in enumerate(rows):
        s = row.find(b"S")
        if s != -1: start = y * w + s
        g = row.find(b"G")
        if g != -1: goal = y * w + g
    if start < 0 or goal < 0: return -1
    if start == goal: return 0
    # Bidirectional BFS on flat indices. distA/distB: -1 unvisited else
    # distance from start / goal. Expand the smaller frontier; a cell reached
    # from both sides gives total = distA + distB. Expanding one level at a
    # time and always taking the smaller frontier keeps the first meeting
    # optimal (standard bidirectional BFS).
    distA = [-1] * (h * w); distB = [-1] * (h * w)
    distA[start] = 0; distB[goal] = 0
    frontA = [start]; frontB = [goal]
    dA = dB = 0
    while frontA and frontB:
        if len(frontA) <= len(frontB):
            nxt = []
            for idx in frontA:
                y, x = divmod(idx, w)
                nd = dA + 1
                if y > 0:
                    n = idx - w
                    if distA[n] == -1 and rows[y - 1][x] != 35:
                        if distB[n] != -1: return nd + distB[n]
                        distA[n] = nd; nxt.append(n)
                if y + 1 < h:
                    n = idx + w
                    if distA[n] == -1 and rows[y + 1][x] != 35:
                        if distB[n] != -1: return nd + distB[n]
                        distA[n] = nd; nxt.append(n)
                if x > 0:
                    n = idx - 1
                    if distA[n] == -1 and rows[y][x - 1] != 35:
                        if distB[n] != -1: return nd + distB[n]
                        distA[n] = nd; nxt.append(n)
                if x + 1 < w:
                    n = idx + 1
                    if distA[n] == -1 and rows[y][x + 1] != 35:
                        if distB[n] != -1: return nd + distB[n]
                        distA[n] = nd; nxt.append(n)
            frontA = nxt; dA += 1
        else:
            nxt = []
            for idx in frontB:
                y, x = divmod(idx, w)
                nd = dB + 1
                if y > 0:
                    n = idx - w
                    if distB[n] == -1 and rows[y - 1][x] != 35:
                        if distA[n] != -1: return nd + distA[n]
                        distB[n] = nd; nxt.append(n)
                if y + 1 < h:
                    n = idx + w
                    if distB[n] == -1 and rows[y + 1][x] != 35:
                        if distA[n] != -1: return nd + distA[n]
                        distB[n] = nd; nxt.append(n)
                if x > 0:
                    n = idx - 1
                    if distB[n] == -1 and rows[y][x - 1] != 35:
                        if distA[n] != -1: return nd + distA[n]
                        distB[n] = nd; nxt.append(n)
                if x + 1 < w:
                    n = idx + 1
                    if distB[n] == -1 and rows[y][x + 1] != 35:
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
