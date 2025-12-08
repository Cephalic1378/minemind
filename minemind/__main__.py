import argparse
from .cli import repl

def main():
    parser = argparse.ArgumentParser(prog="minemind", description="MineMind CLI")
    parser.add_argument("command", nargs="?", default="repl", choices=["repl", "new"],
                        help="repl = start empty REPL; new = start a new game and drop into REPL")
    parser.add_argument("--w", "--width", dest="w", type=int, default=9)
    parser.add_argument("--h", "--height", dest="h", type=int, default=9)
    parser.add_argument("--mines", type=int, default=10)
    parser.add_argument("--seed", type=int, default=None)
    args = parser.parse_args()

    # Both 'repl' and 'new' start the REPL; 'new' prints a banner like the spec example.
    if args.command == "new":
        print(f"New game: {args.w}x{args.h}, {args.mines} mines, seed={args.seed}")
    repl(args.w, args.h, args.mines, args.seed)

if __name__ == "__main__":
    main()
