#!/usr/bin/env python3
"""Sliding 15-Puzzle Blitz prototype.

Brief (make.fun, retrieved 2026-12-27): read a solvable 4x4 board from
stdin (4 lines of 4 space-separated ints, 0 = blank), print the minimum
number of single-tile slides to reach 1..15,0. Free entry, fastest wins.

Algorithm: IDA* (iterative-deepening A*) with the Manhattan-distance
heuristic, updated incrementally (each slide changes it by exactly +-1).
Moves that decrease the heuristic are tried first; the reverse move is
pruned. IDA* with an admissible heuristic returns the exact optimum.
Only `sys` is imported, to keep interpreter/startup CPU low, since the
contest is ranked by CPU time.
"""
import sys

# MD[tile][pos]: Manhattan distance of `tile` at `pos` from its goal cell.
MD = [[0] * 16 for _ in range(16)]
for _t in range(1, 16):
    _gr, _gc = divmod(_t - 1, 4)
    for _p in range(16):
        _r, _c = divmod(_p, 4)
        MD[_t][_p] = abs(_r - _gr) + abs(_c - _gc)

# NEIGHBORS[pos]: cells the blank at `pos` can swap with.
NEIGHBORS = []
for _p in range(16):
    _r, _c = divmod(_p, 4)
    _ns = []
    if _r > 0:
        _ns.append(_p - 4)
    if _r < 3:
        _ns.append(_p + 4)
    if _c > 0:
        _ns.append(_p - 1)
    if _c < 3:
        _ns.append(_p + 1)
    NEIGHBORS.append(tuple(_ns))


def solve(board):
    """Return the exact minimum number of slides, or -1 if unsolvable."""
    blank = board.index(0)

    # Solvability (4x4): inversions + (blank rows above bottom) is even.
    inv = 0
    tiles = [t for t in board if t]
    for i in range(15):
        ti = tiles[i]
        for j in range(i + 1, 15):
            if tiles[j] < ti:
                inv += 1
    if (inv + (3 - blank // 4)) % 2 == 1:
        return -1

    h0 = 0
    for pos, t in enumerate(board):
        if t:
            h0 += MD[t][pos]
    if h0 == 0:
        return 0

    md = MD
    neighbors = NEIGHBORS
    sys.setrecursionlimit(10000)

    # Iterative deepening. f = g + h has the same parity as h0 throughout
    # (each move changes g by +1 and h by +-1), so bounds step by 2.
    bound = h0
    while True:
        next_bound = [1 << 30]
        found = [False]

        def dfs(blank, prev, g, h):
            # Try heuristic-decreasing moves first, then increasing ones.
            for want in (-1, 1):
                for nb in neighbors[blank]:
                    if nb == prev:
                        continue
                    tile = board[nb]
                    delta = md[tile][blank] - md[tile][nb]
                    if delta != want:
                        continue
                    nh = h + delta
                    f = g + 1 + nh
                    if f > bound:
                        if f < next_bound[0]:
                            next_bound[0] = f
                        continue
                    if nh == 0:
                        found[0] = True
                        return True
                    board[blank] = tile
                    board[nb] = 0
                    if dfs(nb, blank, g + 1, nh):
                        return True
                    board[nb] = tile
                    board[blank] = 0
            return False

        if dfs(blank, -1, 0, h0):
            return bound
        bound = next_bound[0]


def main():
    data = sys.stdin.buffer.read().split()
    if len(data) < 16:
        return
    board = [int(x) for x in data[:16]]
    sys.stdout.write(str(solve(board)) + "\n")


if __name__ == "__main__":
    main()
