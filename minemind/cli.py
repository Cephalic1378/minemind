from .render import render_board
from .core.board import Board
from .core.snapshot import save_snapshot, load_snapshot

HELP_TEXT = """Commands:
  help
  show [--reveal]
  open X Y
  flag X Y
  chord X Y
  new W H M [SEED]
  save PATH
  load PATH
  hint                  (stub: prints guidance placeholder)
  step                  (stub: prints 'no-op' placeholder)
  auto [--guess] [--limit N]   (stub: prints placeholder)
  quit
"""

def repl(w: int, h: int, mines: int, seed: int | None):
    print("MineMind — type 'help' for commands.")
    b = Board(width=w, height=h, n_mines=mines, seed=seed)
    while True:
        try:
            cmd = input("minemind> ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            break
        if not cmd:
            continue
        parts = cmd.split()
        op = parts[0].lower()

        if op in ("quit","exit"):
            break

        elif op == "help":
            print(HELP_TEXT)

        elif op == "show":
            reveal = (len(parts) > 1 and parts[1] == "--reveal")
            print(render_board(b, reveal=reveal))

        elif op == "open" and len(parts) == 3:
            x,y = int(parts[1]), int(parts[2])
            ok, lost = b.open(x,y)
            if not ok: print("Out of bounds.")
            elif lost: print("💥 mine! (use 'show --reveal' to inspect)")
            else: print("ok")

        elif op == "flag" and len(parts) == 3:
            x,y = int(parts[1]), int(parts[2])
            if not b.in_bounds(x,y): print("Out of bounds.")
            else: b.toggle_flag(x,y); print("ok")

        elif op == "chord" and len(parts) == 3:
            x,y = int(parts[1]), int(parts[2])
            try:
                changed, lost = b.chord(x,y)
                if lost: print("💥 mine during chord!")
                else: print(f"chord opened {changed}")
            except ValueError as e:
                print(f"Chord error: {e}")

        elif op == "new" and (4 <= len(parts) <= 5):
            W,H,M = int(parts[1]), int(parts[2]), int(parts[3])
            S = int(parts[4]) if len(parts)==5 else None
            b = Board(W,H,M,S)
            print(f"New game: {W}x{H}, {M} mines, seed={S}")
            print(render_board(b))

        elif op == "save" and len(parts) == 2:
            save_snapshot(b, parts[1]); print("saved")

        elif op == "load" and len(parts) == 2:
            b = load_snapshot(parts[1]); print("loaded"); print(render_board(b))

        # ===== policy-friendly stubs =====
        elif op == "hint":
            print("SAFE: (stub) — frontier/logic solver not implemented in this MVP.")

        elif op == "step":
            print("Applied (stub): deterministic step placeholder (no state change).")

        elif op == "auto":
            # parse optional flags but keep behavior as placeholder
            print("Auto (stub): 0 steps; guessing disabled in this MVP.")
        # =================================

        else:
            print("Unknown command. Type 'help'.")
