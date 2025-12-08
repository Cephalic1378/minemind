# minemind/core/rules.py
from __future__ import annotations
from .frontier import build_frontier

# An "action" is ("open", x, y) or ("flag", x, y)

def _apply(board, action):
    kind, x, y = action
    if kind == "open":
        ok, lost = board.open(x, y)
        return ok and not lost, lost
    else:  # "flag"
        board.toggle_flag(x, y)
        return True, False

def deterministic_step(board):
    """
    One *pass* of basic rules (Singles/Fulls).
    Returns list of actions actually applied.
    Re-run until it returns [] to reach a fixed point.
    """
    actions = []
    F = build_frontier(board)
    # Singles: remaining == 0 -> all unknowns are safe (open)
    for c in F:
        if c["remaining"] == 0:
            for (x, y) in c["unknowns"]:
                if not board.is_open[y][x] and not board.is_flag[y][x]:
                    actions.append(("open", x, y))
    # Fulls: remaining == #unknowns -> all unknowns are mines (flag)
    for c in F:
        unk = [p for p in c["unknowns"] if not board.is_open[p[1]][p[0]] and not board.is_flag[p[1]][p[0]]]
        if c["remaining"] == len(unk) and len(unk) > 0:
            for (x, y) in unk:
                actions.append(("flag", x, y))

    # De-duplicate (could overlap from multiple constraints)
    seen = set()
    uniq = []
    for a in actions:
        key = a
        if key not in seen:
            uniq.append(a)
            seen.add(key)

    # Execute in safe order: flags first, then opens (so chord later is legal)
    applied = []
    for a in [*filter(lambda t: t[0] == "flag", uniq),
              *filter(lambda t: t[0] == "open", uniq)]:
        ok, lost = _apply(board, a)
        if lost:
            # If you prefer to never lose from rules, skip opens that would explode.
            # Here we just stop and surface the loss.
            break
        if ok:
            applied.append(a)
    return applied

def deterministic_closure(board, max_loops=10_000):
    """
    Keep applying deterministic_step until no change or max_loops.
    Returns list of all actions applied (in order).
    """
    all_actions = []
    for _ in range(max_loops):
        step = deterministic_step(board)
        if not step:
            break
        all_actions.extend(step)
    return all_actions
