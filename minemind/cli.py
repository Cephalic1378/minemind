from .render import render_board
from .core.board import Board
from .core.snapshot import save_snapshot, load_snapshot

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
        if op == "help":
            print("help | show [--reveal] | open X Y | flag X Y | chord X Y | new W H M [SEED] | save PATH | load PATH | quit")
        elif op == "show":
            reveal = (len(parts) > 1 and parts[1] == "--reveal")
            print(render_board(b, reveal=reveal))
        elif op == "open" and len(parts) == 3:
            x,y = int(parts[1]), int(parts[2])
            ok, lost = b.open(x,y)
            if not ok: print("Out of bounds.")
            elif lost: print("💥 mine! (use 'show --reveal')")
            else: print("ok")
        elif op == "flag" and len(parts) == 3:
            x,y = int(parts[1]), int(parts[2])
            if not b.in_bounds(x,y): print("Out of bounds.")
            else: b.toggle_flag(x,y); print("ok")
        elif op == "chord" and len(parts) == 3:
            x,y = int(parts[1]), int(parts[2])
            try:
                changed, lost = b.chord(x,y)
                if lost: print("💥 mine!")
                else: print(f"chord opened {changed}")
            except ValueError as e:
                print(f"Chord error: {e}")
        elif op == "new" and (4 <= len(parts) <= 5):
            W,H,M = int(parts[1]), int(parts[2]), int(parts[3])
            S = int(parts[4]) if len(parts)==5 else None
            b = Board(W,H,M,S)
            print("New game."); print(render_board(b))
        elif op == "save" and len(parts) == 2:
            save_snapshot(b, parts[1]); print("saved")
        elif op == "load" and len(parts) == 2:
            b = load_snapshot(parts[1]); print("loaded"); print(render_board(b))
        else:
            print("Unknown command.")
