# minemind/core/rules.py
from __future__ import annotations
from .frontier import build_frontier

# An action is ("flag"| "open", x, y)

def _apply(board, action):
    kind, x, y = action
    if kind == "flag":
        board.toggle_flag(x, y)
        return True, False
    ok, lost = board.open(x, y)
    return (ok and not lost), lost

def deterministic_step(board):
    """
    One pass of basic rules:
      - Singles: remaining == 0  -> open all unknowns
      - Fulls:   remaining == #unknowns -> flag all unknowns
    Returns list of actions actually applied.
    """
    F = build_frontier(board)
    actions = []

    # Singles => opens
    for c in F:
        if c["remaining"] == 0:
            for (x, y) in c["unknowns"]:
                if not board.is_open[y][x] and not board.is_flag[y][x]:
                    actions.append(("open", x, y))

    # Fulls => flags
    for c in F:
        unk = [(x, y) for (x, y) in c["unknowns"]
               if not board.is_open[y][x] and not board.is_flag[y][x]]
        if unk and c["remaining"] == len(unk):
            for (x, y) in unk:
                actions.append(("flag", x, y))

    # dedupe, flags first, then opens
    seen, ordered = set(), []
    for a in [*filter(lambda a:a[0]=="flag", actions),
              *filter(lambda a:a[0]=="open", actions)]:
        if a not in seen:
            ordered.append(a); seen.add(a)

    applied = []
    for a in ordered:
        ok, lost = _apply(board, a)
        if lost:
            break
        if ok:
            applied.append(a)
    return applied

def deterministic_closure(board, max_loops=10000):
    """Keep applying deterministic_step until no change."""
    out = []
    for _ in range(max_loops):
        step = deterministic_step(board)
        if not step:
            break
        out.extend(step)
    return out
