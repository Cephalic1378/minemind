# minemind/__main__.py
from __future__ import annotations
import sys, json, random, argparse
from pathlib import Path

# Your Board implementation:
from minemind.core.board import Board
from minemind.core.rules import deterministic_step, deterministic_closure
from minemind.core.frontier import build_frontier, unknown_cells

# --------- simple text UI helpers ----------
def _print_board(b, out):
    """
    Fixed-width, ASCII-only grid printer.
    Each cell is 3 chars wide, so columns always line up:
      ' . ' hidden, ' F ' flag, '   ' zero, ' 1 '..' 8 ' numbers.
    """
    # Header: columns as 3-wide right-aligned
    out.write("    " + "".join(f"{x:>3}" for x in range(b.width)) + "\n")
    for y in range(b.height):
        row_chunks = []
        for x in range(b.width):
            if b.is_flag[y][x]:
                cell = "F"
            elif not b.is_open[y][x]:
                cell = "."              # use ASCII dot for hidden
            else:
                v = b.adj_count[y][x]
                cell = "" if v == 0 else str(v)  # blanks for zeros
            row_chunks.append(f"{cell:>3}")      # always width 3
        out.write(f"{y:>3} " + "".join(row_chunks) + "\n")

def _parse_xy(args):
    if len(args) != 2:
        raise ValueError("need: x y")
    return int(args[0]), int(args[1])

# --------- commands ----------
class State:
    def __init__(self):
        self.board: Board | None = None
        self.out = sys.stdout

def cmd_new(st: State, args):
    ap = argparse.ArgumentParser(prog="new", add_help=False)
    ap.add_argument("--w", type=int, required=True)
    ap.add_argument("--h", type=int, required=True)
    ap.add_argument("--mines", type=int, required=True)
    ap.add_argument("--seed", type=int, default=None)
    ns = ap.parse_args(args)
    st.board = Board(ns.w, ns.h, ns.mines, seed=ns.seed)
    st.out.write(f"New game: {ns.w}x{ns.h}, {ns.mines} mines, seed={ns.seed}\n")

def cmd_show(st: State, args):
    _print_board(st.board, st.out)

def cmd_open(st: State, args):
    x, y = _parse_xy(args)
    ok, lost = st.board.open(x, y)
    if lost:
        st.out.write("💥 BOOM! You hit a mine.\n")
    _print_board(st.board, st.out)

def cmd_flag(st: State, args):
    x, y = _parse_xy(args)
    st.board.toggle_flag(x, y)
    _print_board(st.board, st.out)

def cmd_chord(st: State, args):
    x, y = _parse_xy(args)
    try:
        _, lost = st.board.chord(x, y)
        if lost: st.out.write("💥 BOOM during chord.\n")
    except Exception as e:
        st.out.write(f"Chord error: {e}\n")
    _print_board(st.board, st.out)

def cmd_hint(st: State, args):
    b = st.board
    F = build_frontier(b)
    for c in F:
        if c["remaining"] == 0 and c["unknowns"]:
            x, y = c["unknowns"][0]
            st.out.write(f"SAFE: ({x},{y}) — remaining=0 near ({c['x']},{c['y']})\n")
            return
        if c["remaining"] == len(c["unknowns"]) and c["unknowns"]:
            x, y = c["unknowns"][0]
            st.out.write(f"MINE: ({x},{y}) — remaining==unknowns near ({c['x']},{c['y']})\n")
            return
    unk = unknown_cells(b)
    if not unk:
        st.out.write("No unknowns left.\n"); return
    x, y = random.choice(unk)
    st.out.write(f"GUESS: try open ({x},{y}) — no deterministic rule available\n")

def cmd_step(st: State, args):
    acts = deterministic_closure(st.board)
    if not acts:
        st.out.write("No deterministic progress.\n")
    else:
        flagged = [(x,y) for (k,x,y) in acts if k=="flag"]
        opened  = [(x,y) for (k,x,y) in acts if k=="open"]
        if flagged: st.out.write(f"Flagged: {flagged}\n")
        if opened:  st.out.write(f"Opened: {opened}\n")
    _print_board(st.board, st.out)

def cmd_auto(st: State, args):
    ap = argparse.ArgumentParser(prog="auto", add_help=False)
    ap.add_argument("--guess", action="store_true")
    ap.add_argument("--limit", type=int, default=100)
    ns = ap.parse_args(args)

    steps = 0
    while steps < ns.limit:
        acts = deterministic_closure(st.board)
        if acts:
            steps += 1
            continue
        if not ns.guess:
            break
        unk = unknown_cells(st.board)
        if not unk:
            break
        x, y = random.choice(unk)
        ok, lost = st.board.open(x, y)
        steps += 1
        if lost:
            st.out.write(f"Auto guessed ({x},{y}) → BOOM.\n")
            break
    st.out.write(f"Auto finished after {steps} steps.\n")
    _print_board(st.board, st.out)

def cmd_save(st: State, args):
    if len(args) != 1: raise ValueError("save <file.json>")
    path = Path(args[0])
    snap = st.board.to_snapshot() if hasattr(st.board, "to_snapshot") else None
    if snap is None:
        raise RuntimeError("Board.to_snapshot() not implemented")
    path.write_text(json.dumps(snap))
    st.out.write(f"Saved {path}\n")

def cmd_load(st: State, args):
    if len(args) != 1: raise ValueError("load <file.json>")
    path = Path(args[0])
    snap = json.loads(path.read_text())
    st.board = Board.from_snapshot(snap) if hasattr(Board, "from_snapshot") else None
    if st.board is None:
        raise RuntimeError("Board.from_snapshot() not implemented")
    st.out.write(f"Loaded {path}\n")

HELP = {
    "new":   "new --w W --h H --mines M [--seed S]    start a new game",
    "show":  "show                                     print the board",
    "open":  "open X Y                                 open a cell",
    "flag":  "flag X Y                                 toggle flag",
    "chord": "chord X Y                                open neighbors when flags match number",
    "hint":  "hint                                     show a safe/mine suggestion if determinable",
    "step":  "step                                     apply deterministic rules until stuck",
    "auto":  "auto [--guess] [--limit N]               iterate step; guess if stuck",
    "save":  "save FILE.json                           save snapshot",
    "load":  "load FILE.json                           load snapshot",
    "quit":  "quit                                     exit",
}

DISPATCH = {
    "new": cmd_new, "show": cmd_show, "open": cmd_open, "flag": cmd_flag,
    "chord": cmd_chord, "hint": cmd_hint, "step": cmd_step, "auto": cmd_auto,
    "save": cmd_save, "load": cmd_load,
}

def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    # If called with "new ..." directly, run a one-shot then enter REPL
    st = State()
    if argv and argv[0] == "new":
        cmd_new(st, argv[1:])
    # REPL
    while True:
        try:
            line = input("minemind> ").strip()
        except (EOFError, KeyboardInterrupt):
            break
        if not line:
            continue
        parts = line.split()
        cmd, args = parts[0], parts[1:]
        if cmd == "help":
            for k in HELP: print(f"{k:<6}  {HELP[k]}")
            continue
        if cmd == "quit":
            break
        if cmd not in DISPATCH:
            print("Unknown command. Type 'help'."); continue
        if st.board is None and cmd not in ("new","load"):
            print("Start a game with 'new' or 'load' first."); continue
        try:
            DISPATCH[cmd](st, args)
        except SystemExit:
            # argparse inside commands may raise this; ignore to keep REPL alive
            pass
        except Exception as e:
            print(f"Error: {e}")

if __name__ == "__main__":
    main()
