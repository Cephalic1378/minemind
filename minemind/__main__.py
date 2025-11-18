import argparse
from .cli import repl

def main():
    parser = argparse.ArgumentParser(prog="minemind", description="MineMind CLI")
    parser.add_argument("command", nargs="?", default="repl")
    parser.add_argument("--w", type=int, default=9)
    parser.add_argument("--h", type=int, default=9)
    parser.add_argument("--mines", type=int, default=10)
    parser.add_argument("--seed", type=int, default=None)
    args = parser.parse_args()
    repl(args.w, args.h, args.mines, args.seed)

if __name__ == "__main__":
    main()
