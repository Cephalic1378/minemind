# minemind/core/frontier.py
from __future__ import annotations

def _nbrs(w, h, x, y):
    for dx in (-1, 0, 1):
        for dy in (-1, 0, 1):
            if dx == 0 and dy == 0:
                continue
            nx, ny = x + dx, y + dy
            if 0 <= nx < w and 0 <= ny < h:
                yield nx, ny

def build_frontier(board):
    """
    Return list of constraints:
      dict(x=int,y=int, value=int, unknowns=[(x,y),...], remaining=int)
    Only considers OPEN numbered cells (>0) that touch at least one unknown.
    """
    F = []
    w, h = board.width, board.height
    for y in range(h):
        for x in range(w):
            if board.is_open[y][x]:
                v = board.adj_count[y][x]
                if v <= 0:
                    continue
                unknowns = []
                flags = 0
                for nx, ny in _nbrs(w, h, x, y):
                    if board.is_flag[ny][nx]:
                        flags += 1
                    elif not board.is_open[ny][nx]:
                        unknowns.append((nx, ny))
                if unknowns:
                    rem = v - flags
                    F.append({"x": x, "y": y, "value": v,
                              "unknowns": unknowns, "remaining": rem})
    return F

def unknown_cells(board):
    """All hidden, unflagged cells as (x,y)."""
    w, h = board.width, board.height
    out = []
    for y in range(h):
        for x in range(w):
            if not board.is_open[y][x] and not board.is_flag[y][x]:
                out.append((x, y))
    return out
